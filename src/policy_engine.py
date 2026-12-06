"""
FLEAM-inspired Monitor and Policing Module (MPM) & DDoS Policy Module (DPM).
Tracks repeat offenses per device (Source IP) in a sliding time window or batch CSV,
and classifies device danger profiles directly from the 22 canonical features.
"""

from __future__ import annotations

import time
import subprocess
import platform
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Any, Tuple
import pandas as pd
import numpy as np


def apply_os_firewall_rule(ip: str, action: str = "block") -> Tuple[bool, str]:
    """
    Applies or removes a genuine OS-level firewall rule.
    Works on Windows (netsh advfirewall) and Linux (iptables).
    Safeguards loopback/localhost so the local machine is never locked out.
    """
    clean_ip = str(ip).strip()
    if clean_ip in ("127.0.0.1", "localhost", "::1", "0.0.0.0"):
        return False, "Skipped local host/loopback address to avoid locking out web server."

    rule_name = f"FED_DDOS_BLOCK_{clean_ip.replace('.', '_').replace(':', '_')}"
    system_os = platform.system().lower()

    try:
        if "windows" in system_os:
            if action == "block":
                cmd = f'netsh advfirewall firewall add rule name="{rule_name}" dir=in action=block remoteip={clean_ip}'
            else:
                cmd = f'netsh advfirewall firewall delete rule name="{rule_name}"'
            proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if proc.returncode == 0:
                return True, f"Windows Firewall rule executed ({action.upper()})"
            return False, f"Firewall command exited with error (Run terminal as Administrator): {proc.stderr.strip() or proc.stdout.strip()}"

        elif "linux" in system_os:
            flag = "-A" if action == "block" else "-D"
            cmd = f"iptables {flag} INPUT -s {clean_ip} -j DROP"
            proc = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if proc.returncode == 0:
                return True, f"Linux iptables rule executed ({action.upper()})"
            return False, f"iptables error: {proc.stderr.strip()}"

        return False, f"Unsupported OS for direct firewall execution: {system_os}"
    except Exception as e:
        return False, f"Firewall execution failed: {e}"


@dataclass
class DeviceIncident:
    timestamp: float
    confidence: float
    features: Optional[Dict[str, float]] = None
    flow_id: Optional[Any] = None


@dataclass
class ThreatReport:
    ip: str
    total_attacks: int
    avg_confidence: float
    first_seen: float
    last_seen: float
    threat_level: str          # LOW, SUSPICIOUS, CRITICAL (Repeat Attacker)
    behavioral_category: str   # Volumetric Flooder, Heavy Payload Saturator, Low & Slow Attacker, etc.
    primary_signature: str     # e.g. "Packets/s: 14,200 | Avg Pkt Size: 44 B"
    mitigation_rule: str
    is_blocked: bool = False


def categorize_from_features(feat_dict: Dict[str, float]) -> Tuple[str, str]:
    """
    Categorizes the attack behavior using the 22 canonical features:
    1. Volumetric Flooder (high Flow Packets/s, small packet sizes)
    2. Heavy Payload Saturator (huge Flow Bytes/s, large Packet Length Mean)
    3. Low & Slow Stealth Attacker (long Flow Duration, high Flow IAT Mean, few packets)
    4. Asymmetric One-Way Blaster (Total Fwd Packets >> Total Backward Packets, 0 ACKs)
    5. High-Frequency Distributed Node (moderate rate, standard size)
    """
    pkt_rate = float(feat_dict.get("Flow Packets/s", 0.0))
    byte_rate = float(feat_dict.get("Flow Bytes/s", 0.0))
    duration_us = float(feat_dict.get("Flow Duration", 0.0))
    mean_len = float(feat_dict.get("Packet Length Mean", feat_dict.get("Average Packet Size", 0.0)))
    iat_mean = float(feat_dict.get("Flow IAT Mean", 0.0))
    fwd_pkts = float(feat_dict.get("Total Fwd Packets", 0.0))
    bwd_pkts = float(feat_dict.get("Total Backward Packets", 0.0))

    if pkt_rate > 1000 or (mean_len <= 80 and pkt_rate > 100):
        category = "🤖 Volumetric Flooder"
        sig = f"Packets/s: {pkt_rate:,.0f} | Avg Size: {mean_len:.0f} B"
    elif byte_rate > 500_000 or mean_len >= 800:
        category = "💣 Heavy Payload Saturator"
        sig = f"Bytes/s: {byte_rate:,.0f} | Avg Size: {mean_len:.0f} B"
    elif duration_us > 10_000_000 and (pkt_rate < 50 or iat_mean > 500_000):
        category = "🐢 Low & Slow Attacker"
        sig = f"Duration: {duration_us/1e6:.1f}s | Flow IAT: {iat_mean/1e3:.1f}ms"
    elif fwd_pkts > 4 and bwd_pkts == 0:
        category = "🔀 Asymmetric One-Way Blaster"
        sig = f"Fwd Pkts: {int(fwd_pkts)} vs Bwd: 0 (No ACKs)"
    else:
        category = "⚡ High-Frequency Flooder"
        sig = f"Packets/s: {pkt_rate:,.0f} | Bytes/s: {byte_rate:,.0f}"

    return category, sig


class FLEAMPolicyEngine:
    """
    FLEAM Policy Engine for Attacker-Centric Device Tracking.
    Tracks DDoS occurrences per Source IP over a sliding window
    AND classifies dangerous device profiles from the 22 features.
    """

    def __init__(
        self,
        alert_threshold: int = 3,
        window_seconds: float = 60.0,
        cooldown_seconds: float = 15.0,
    ):
        self.alert_threshold = alert_threshold
        self.window_seconds = window_seconds
        self.cooldown_seconds = cooldown_seconds

        # In-memory tracking: ip -> list of DeviceIncident
        self.history: Dict[str, List[DeviceIncident]] = defaultdict(list)
        # Prevent alert flooding: ip -> last_alert_timestamp
        self.last_alert_time: Dict[str, float] = defaultdict(float)
        # Quarantined / Blocklisted IPs
        self.blocked_ips: set[str] = set()
        # Detailed blocked device metadata: ip -> dict
        self.blocked_devices: Dict[str, Dict[str, Any]] = {}

    def is_ip_blocked(self, src_ip: Optional[str]) -> bool:
        """Check if an IP is currently quarantined/blocked."""
        if not src_ip:
            return False
        return str(src_ip).strip() in self.blocked_ips

    def block_ip(self, src_ip: str, reason: str = "Manual / High DDoS Frequency", enforce_os_firewall: bool = True) -> Dict[str, Any]:
        """Explicitly add an IP to the quarantine/blocklist and optionally apply OS firewall rule."""
        clean_ip = str(src_ip).strip()
        self.blocked_ips.add(clean_ip)

        firewall_status = "Simulated / Logged"
        if enforce_os_firewall:
            success, msg = apply_os_firewall_rule(clean_ip, action="block")
            firewall_status = msg

        rule_text = f'netsh advfirewall firewall add rule name="FED_DDOS_BLOCK_{clean_ip}" dir=in action=block remoteip={clean_ip}' if "windows" in platform.system().lower() else f"iptables -A INPUT -s {clean_ip} -j DROP"

        device_info = {
            "ip": clean_ip,
            "blocked_at": time.time(),
            "reason": reason,
            "rule": rule_text,
            "firewall_status": firewall_status,
            "attack_count": len(self.history.get(clean_ip, [])),
        }
        self.blocked_devices[clean_ip] = device_info
        return device_info

    def unblock_ip(self, src_ip: str, enforce_os_firewall: bool = True) -> Tuple[bool, str]:
        """Remove an IP from the quarantine/blocklist and remove OS firewall rule."""
        clean_ip = str(src_ip).strip()
        self.blocked_ips.discard(clean_ip)
        self.blocked_devices.pop(clean_ip, None)
        self.history.pop(clean_ip, None)

        if enforce_os_firewall:
            return apply_os_firewall_rule(clean_ip, action="unblock")
        return True, "Unblocked in application state."

    def get_blocked_list(self) -> List[Dict[str, Any]]:
        """Return list of currently blocked devices."""
        return list(self.blocked_devices.values())

    def record_flow(
        self,
        src_ip: Optional[str],
        is_ddos: bool,
        confidence: float,
        features: Optional[Dict[str, float]] = None,
        timestamp: Optional[float] = None,
        flow_id: Optional[Any] = None,
    ) -> Optional[ThreatReport]:
        """
        Record a live flow decision. If the device exceeds the threshold
        of repeat attacks in the time window, returns a ThreatReport.
        """
        if not src_ip or str(src_ip).strip() in ("", "nan", "None", "0.0.0.0"):
            return None

        src_ip = str(src_ip).strip()
        now = timestamp if timestamp is not None else time.time()

        if not is_ddos:
            return None

        # Clean old entries outside the sliding window
        self.history[src_ip] = [
            inc for inc in self.history[src_ip]
            if (now - inc.timestamp) <= self.window_seconds
        ]
        self.history[src_ip].append(
            DeviceIncident(timestamp=now, confidence=confidence, features=features, flow_id=flow_id)
        )

        count = len(self.history[src_ip])
        avg_conf = float(np.mean([inc.confidence for inc in self.history[src_ip]]))
        first_seen = self.history[src_ip][0].timestamp
        last_seen = self.history[src_ip][-1].timestamp

        # Determine threat level
        if count >= self.alert_threshold:
            threat_level = "CRITICAL (Repeat Attacker)"
            self.block_ip(src_ip, reason=f"Exceeded {self.alert_threshold} DDoS attacks in {int(self.window_seconds)}s")
            is_blocked = True
        elif count >= 2:
            threat_level = "SUSPICIOUS"
            is_blocked = False
        else:
            threat_level = "LOW (Single Detection)"
            is_blocked = False

        # Compute behavior from latest features
        if features:
            category, sig = categorize_from_features(features)
        else:
            category, sig = "⚡ Malicious Node", f"Conf: {confidence*100:.1f}%"

        mitigation_rule = f"iptables -A INPUT -s {src_ip} -j DROP"

        report = ThreatReport(
            ip=src_ip,
            total_attacks=count,
            avg_confidence=avg_conf,
            first_seen=first_seen,
            last_seen=last_seen,
            threat_level=threat_level,
            behavioral_category=category,
            primary_signature=sig,
            mitigation_rule=mitigation_rule,
            is_blocked=is_blocked,
        )

        # Trigger alert if repeat threshold breached and not in cooldown
        if count >= self.alert_threshold:
            if (now - self.last_alert_time[src_ip]) >= self.cooldown_seconds:
                self.last_alert_time[src_ip] = now
                self._trigger_console_alert(report)
                return report

        return None

    def analyze_batch_dataframe(
        self,
        df_raw: pd.DataFrame,
        predictions: np.ndarray,
        confidences: np.ndarray,
    ) -> List[ThreatReport]:
        """
        Analyzes a batch CSV prediction set. Detects repeated attacks per device
        and ranks the most severe repeat offenders with their feature-based threat category.
        """
        # Search for IP column
        ip_col = None
        for candidate in ["Src IP", "Source IP", "src_ip", "ip.src", "Source", "srcip", "source_ip"]:
            for col in df_raw.columns:
                if str(col).strip().lower() == candidate.lower():
                    ip_col = col
                    break
            if ip_col:
                break

        ddos_indices = np.where(predictions == 1)[0]
        if len(ddos_indices) == 0:
            return []

        # Case 1: IP column present -> Group by IP
        if ip_col:
            ip_incidents: Dict[str, List[Tuple[float, Dict[str, float]]]] = defaultdict(list)
            for idx in ddos_indices:
                raw_ip = df_raw.iloc[idx][ip_col]
                if pd.isna(raw_ip) or str(raw_ip).strip() in ("", "None", "0.0.0.0"):
                    continue
                ip = str(raw_ip).strip()
                conf = float(confidences[idx])
                row_dict = df_raw.iloc[idx].to_dict()
                ip_incidents[ip].append((conf, row_dict))

            reports = []
            for ip, items in ip_incidents.items():
                count = len(items)
                avg_conf = float(np.mean([it[0] for it in items]))
                if count >= self.alert_threshold:
                    threat_level = "CRITICAL (Repeat Attacker)"
                    is_blocked = True
                elif count >= 2:
                    threat_level = "SUSPICIOUS"
                    is_blocked = False
                else:
                    threat_level = "LOW"
                    is_blocked = False

                # Representative features from the highest-confidence flow
                best_item = max(items, key=lambda x: x[0])
                category, sig = categorize_from_features(best_item[1])

                reports.append(
                    ThreatReport(
                        ip=ip,
                        total_attacks=count,
                        avg_confidence=avg_conf,
                        first_seen=0.0,
                        last_seen=0.0,
                        threat_level=threat_level,
                        behavioral_category=category,
                        primary_signature=sig,
                        mitigation_rule=f"iptables -A INPUT -s {ip} -j DROP",
                        is_blocked=is_blocked,
                    )
                )

            reports.sort(key=lambda r: (r.total_attacks, r.avg_confidence), reverse=True)
            return reports

        # Case 2: No IP column -> Cluster attacks into feature-based behavioral categories
        cat_counts: Dict[str, List[float]] = defaultdict(list)
        cat_sigs: Dict[str, str] = {}
        for idx in ddos_indices:
            row_dict = df_raw.iloc[idx].to_dict()
            cat, sig = categorize_from_features(row_dict)
            cat_counts[cat].append(float(confidences[idx]))
            cat_sigs[cat] = sig

        fallback_reports = []
        for cat, confs in cat_counts.items():
            count = len(confs)
            avg_c = float(np.mean(confs))
            fallback_reports.append(
                ThreatReport(
                    ip="Multiple Unknown Devices (Feature Clustered)",
                    total_attacks=count,
                    avg_confidence=avg_c,
                    first_seen=0.0,
                    last_seen=0.0,
                    threat_level="CRITICAL (High-Volume Cluster)" if count >= 10 else "SUSPICIOUS",
                    behavioral_category=cat,
                    primary_signature=cat_sigs[cat],
                    mitigation_rule="Apply Flow-Rate Limiting on Cluster Signature",
                    is_blocked=False,
                )
            )

        fallback_reports.sort(key=lambda r: r.total_attacks, reverse=True)
        return fallback_reports

    def _trigger_console_alert(self, report: ThreatReport) -> None:
        """Prints a high-visibility terminal alert and emits console audio beep."""
        try:
            import winsound
            winsound.Beep(1200, 300)
        except Exception:
            pass

        sep = "!" * 74
        print(f"\n{sep}")
        print(f" [CRITICAL SECURITY ALERT] REPEAT DDoS ATTACK FROM SAME DEVICE!")
        print(f"   Offending Device IP : {report.ip}")
        print(f"   Repeat Burst Count  : {report.total_attacks} incidents in {int(self.window_seconds)}s window")
        print(f"   Avg Confidence      : {report.avg_confidence * 100:.2f}%")
        print(f"   Threat Category     : {report.behavioral_category}")
        print(f"   Feature Signature   : {report.primary_signature}")
        print(f"   FLEAM Device Status : {report.threat_level}")
        print(f"   Enforced Mitigation : {report.mitigation_rule}")
        print(f"{sep}\n")
