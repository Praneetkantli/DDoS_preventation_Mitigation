"""
Generates a detailed, publication-style monochrome architecture diagram (PNG & SVG)
specifically for the Live Detection, Batch CSV Prediction, FLEAM Policy Engine,
OS Firewall Enforcement, and Web Dashboard (the inference & mitigation half).

Outputs (new files; does not modify architecture_diagram.* or training_architecture_diagram.*):
- docs/live_architecture_diagram.png
- docs/live_architecture_diagram.svg
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PNG_OUT = os.path.join(DOCS_DIR, "live_architecture_diagram.png")
SVG_OUT = os.path.join(DOCS_DIR, "live_architecture_diagram.svg")


def draw_net_icon(ax, cx, cy, r=0.8):
    """Minimal monochrome network/globe icon."""
    c = patches.Circle((cx, cy), r, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    e = patches.Ellipse((cx, cy), r * 0.95, r * 2.0, facecolor="none", edgecolor="#111827", lw=1.0, zorder=7)
    ax.add_patch(c)
    ax.add_patch(e)
    ax.plot([cx - r, cx + r], [cy, cy], color="#111827", lw=1.0, zorder=7)


def draw_funnel_icon(ax, cx, cy, w=1.6, h=1.6):
    """Minimal monochrome filter/extractor funnel icon."""
    pts = [
        (cx - w / 2, cy + h / 2),
        (cx + w / 2, cy + h / 2),
        (cx + w * 0.14, cy - h * 0.05),
        (cx + w * 0.14, cy - h / 2),
        (cx - w * 0.14, cy - h / 2 + h * 0.12),
        (cx - w * 0.14, cy - h * 0.05),
    ]
    poly = patches.Polygon(pts, closed=True, facecolor="#ffffff", edgecolor="#111827", lw=1.2, zorder=6)
    ax.add_patch(poly)


def draw_gear_icon(ax, cx, cy, r=0.72):
    """Minimal monochrome inference/model node icon."""
    c1 = patches.Circle((cx, cy), r, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    c2 = patches.Circle((cx, cy), r * 0.42, facecolor="#e5e7eb", edgecolor="#111827", lw=1.2, zorder=7)
    ax.add_patch(c1)
    ax.add_patch(c2)


def draw_shield_icon(ax, cx, cy, w=1.5, h=1.7):
    """Minimal monochrome shield/quarantine icon."""
    pts = [
        (cx - w / 2, cy + h * 0.42),
        (cx, cy + h * 0.55),
        (cx + w / 2, cy + h * 0.42),
        (cx + w * 0.42, cy - h * 0.12),
        (cx, cy - h * 0.55),
        (cx - w * 0.42, cy - h * 0.12),
    ]
    poly = patches.Polygon(pts, closed=True, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    ax.add_patch(poly)


def draw_lock_icon(ax, cx, cy, w=1.4, h=1.6):
    """Minimal monochrome firewall/lock icon."""
    body = patches.Rectangle((cx - w / 2, cy - h * 0.45), w, h * 0.58,
                             facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    arc = patches.Arc((cx, cy + h * 0.13), w * 0.68, h * 0.65, theta1=0, theta2=180,
                      edgecolor="#111827", lw=1.3, zorder=6)
    ax.add_patch(body)
    ax.add_patch(arc)


def draw_chart_icon(ax, cx, cy, w=1.8, h=1.5):
    """Minimal monochrome dashboard/telemetry icon."""
    ax.plot([cx - w / 2, cx - w / 2, cx + w / 2],
            [cy + h / 2, cy - h / 2, cy - h / 2], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx - w * 0.35, cx - w * 0.05, cx + w * 0.15, cx + w * 0.42],
            [cy - h * 0.22, cy + h * 0.18, cy - h * 0.05, cy + h * 0.38],
            color="#111827", lw=1.4, zorder=7)


def draw_box(ax, x, y, w, h, title=None, lines=None, bg="#ffffff", border="#111827",
             lw=1.7, title_size=11.5, line_size=9.2, header_band=False, rounding=0.45, zorder=3):
    """Draws a crisp monochrome box with optional header band and big bold text."""
    rect = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.12,rounding_size={rounding}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=zorder
    )
    ax.add_patch(rect)

    if header_band and title:
        band_h = min(3.5, h * 0.22)
        band = patches.FancyBboxPatch(
            (x, y + h - band_h), w, band_h,
            boxstyle=f"round,pad=0.12,rounding_size={rounding}",
            facecolor="#e5e7eb", edgecolor=border, linewidth=lw, zorder=zorder + 1
        )
        ax.add_patch(band)
        ax.text(x + w / 2, y + h - band_h / 2, title,
                ha="center", va="center", color="#000000",
                fontsize=title_size, weight="bold", zorder=zorder + 2)
        if lines:
            body_cy = y + (h - band_h) / 2
            ax.text(x + w / 2, body_cy, "\n".join(lines),
                    ha="center", va="center", color="#111827",
                    fontsize=line_size, weight="bold", linespacing=1.32, zorder=zorder + 2)
    else:
        if title and lines:
            ax.text(x + w / 2, y + h * 0.74, title,
                    ha="center", va="center", color="#000000",
                    fontsize=title_size, weight="bold", zorder=zorder + 1)
            ax.text(x + w / 2, y + h * 0.31, "\n".join(lines),
                    ha="center", va="center", color="#111827",
                    fontsize=line_size, weight="bold", linespacing=1.26, zorder=zorder + 1)
        elif title:
            ax.text(x + w / 2, y + h / 2, title,
                    ha="center", va="center", color="#000000",
                    fontsize=title_size, weight="bold", zorder=zorder + 1)


def draw_arrow(ax, x1, y1, x2, y2, label=None, label_offset=(0, 0), lw=1.7, style="-|>", ls="-", zorder=6):
    """Draws a crisp black arrow with optional centered label."""
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle=style, color="#111827", lw=lw, linestyle=ls, mutation_scale=13),
        zorder=zorder
    )
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", color="#000000",
                fontsize=8.9, weight="bold",
                bbox=dict(boxstyle="square,pad=0.18", facecolor="#ffffff", edgecolor="none"),
                zorder=zorder + 1)


def create_live_architecture():
    fig = plt.figure(figsize=(20, 11.5), dpi=220)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")

    # Main Title above outer frame
    ax.text(50, 96.8, "FEDERATED DDoS DETECTION — LIVE DETECTION & MITIGATION ARCHITECTURE",
            ha="center", va="center", color="#000000", fontsize=19.2, weight="bold")
    ax.text(50, 94.0, "webapp/app.py  |  src/policy_engine.py  |  src/live_predict.py  (Live Capture · CSV Batch · FLEAM Policy · OS Firewall)",
            ha="center", va="center", color="#374151", fontsize=11.0, weight="bold")

    # Outer IEEE-style bounding frame
    outer = patches.Rectangle((1.6, 4.2), 96.8, 87.6,
                              facecolor="#ffffff", edgecolor="#111827", linewidth=2.0, zorder=1)
    ax.add_patch(outer)

    # =========================================================================
    # ROW 1 (TOP: LEFT -> RIGHT) — INGESTION, EXTRACTION, INFERENCE, QUARANTINE
    # =========================================================================

    # 1. TRAFFIC INGESTION (x=3.2..21.2, y=62.5..89.5)
    draw_box(ax, 3.2, 62.5, 18.0, 27.0, title="  1. TRAFFIC INGESTION",
             bg="#f9fafb", header_band=True, title_size=11.3, zorder=2)
    draw_net_icon(ax, 4.7, 87.75, r=0.75)
    draw_box(ax, 4.4, 76.2, 15.6, 8.2, title="Live Packet Sniffer",
             lines=["Scapy/Npcap (cnt=35)", "Wi-Fi/Lo -> traffic.pcap"],
             title_size=10.6, line_size=8.8, zorder=4)
    draw_box(ax, 4.4, 64.1, 15.6, 8.2, title="Batch CSV & CLI",
             lines=["POST /api/predict-csv", "live_predict.py (--watch)"],
             title_size=10.6, line_size=8.8, zorder=4)

    # Parallel Arrows 1 -> 2 (Live Packets & Batch CSV)
    draw_arrow(ax, 21.4, 80.3, 24.8, 80.3, label="Pkts", label_offset=(0, 1.8))
    draw_arrow(ax, 21.4, 68.2, 24.8, 68.2, label="CSV", label_offset=(0, 1.8))

    # 2. FLOW & FEATURE EXTRACTION (x=25.0..49.8, y=62.5..89.5)
    draw_box(ax, 25.0, 62.5, 24.8, 27.0, title="  2. FLOW & INPUT PREP",
             bg="#f9fafb", header_band=True, title_size=11.3, zorder=2)
    draw_funnel_icon(ax, 26.8, 87.75, w=1.4, h=1.4)
    draw_box(ax, 26.2, 76.2, 22.4, 8.2, title="Flow Grouping / Validation",
             lines=["Live: extract_features_inline()", "CSV: 22-col map & ±inf->0"],
             title_size=10.5, line_size=8.7, zorder=4)
    draw_box(ax, 26.2, 64.1, 10.6, 8.2, title="22 Features",
             lines=["Duration, Pkts/s,", "Bytes/s, IAT, Len"],
             title_size=10.4, line_size=8.8, zorder=4)
    draw_box(ax, 38.0, 64.1, 10.6, 8.2, title="Metadata",
             lines=["Src/Dst IP, Port,", "Proto, Timestamp"],
             title_size=10.4, line_size=8.8, zorder=4)
    draw_arrow(ax, 31.5, 76.0, 31.5, 72.5)
    draw_arrow(ax, 43.3, 76.0, 43.3, 72.5)

    # Arrow 2 -> 3
    draw_arrow(ax, 50.0, 76.0, 53.8, 76.0, label="df_flows", label_offset=(0, 1.9))

    # 3. READ-ONLY INFERENCE (x=54.0..76.4, y=62.5..89.5)
    draw_box(ax, 54.0, 62.5, 22.4, 27.0, title="  3. READ-ONLY INFERENCE",
             bg="#f9fafb", header_band=True, title_size=11.3, zorder=2)
    draw_gear_icon(ax, 55.6, 87.75, r=0.70)
    draw_box(ax, 55.2, 76.2, 20.0, 8.2, title="Load Trained Artifacts",
             lines=["global_model.keras / .h5", "scaler.pkl (transform only)"],
             title_size=10.6, line_size=8.9, zorder=4)
    draw_box(ax, 55.2, 64.1, 20.0, 8.2, title="Predict & Classify",
             lines=["predict_flows() (No Retrain)", "Thres: 0.80 Live | 0.50 CSV"],
             title_size=10.6, line_size=8.9, zorder=4)
    draw_arrow(ax, 65.2, 76.0, 65.2, 72.5, label="X_scaled", label_offset=(3.2, 0))

    # Arrow 3 -> 4
    draw_arrow(ax, 76.6, 76.0, 79.8, 76.0, label="Verdict", label_offset=(0, 1.9))

    # 4. QUARANTINE FILTER & LOGGING (x=80.0..96.8, y=62.5..89.5)
    draw_box(ax, 80.0, 62.5, 16.8, 27.0, title="  4. FLOW FILTER",
             bg="#f9fafb", header_band=True, title_size=11.3, zorder=2)
    draw_shield_icon(ax, 81.8, 87.75, w=1.35, h=1.5)
    draw_box(ax, 81.1, 76.2, 14.6, 8.2, title="Blocked Check",
             lines=["is_ip_blocked(Src)", "Drop Blocked Flows"],
             title_size=10.4, line_size=8.7, zorder=4)
    draw_box(ax, 81.1, 64.1, 14.6, 8.2, title="CSV Storage",
             lines=["live_dataset.csv", "predictions.csv"],
             title_size=10.4, line_size=8.7, zorder=4)
    draw_arrow(ax, 88.4, 76.0, 88.4, 72.5, label="Allowed", label_offset=(2.9, 0))

    # =========================================================================
    # ROW 2 (BOTTOM: RIGHT -> LEFT SNAKE FLOW) — POLICY, FIREWALL, DASHBOARD
    # =========================================================================

    # 5. FLEAM POLICY ENGINE (x=47.5..96.8, y=6.0..54.5)
    draw_box(ax, 47.5, 6.0, 49.3, 48.5, title="5. FLEAM POLICY ENGINE (src/policy_engine.py)",
             bg="#f9fafb", header_band=True, title_size=11.6, zorder=2)

    # Connector Module 4 -> Module 5 (straight down at x=88.4, label to the right so zero overlap)
    draw_arrow(ax, 88.4, 62.3, 88.4, 54.7, label="Active Flows", label_offset=(4.3, 0.0))

    # 5a. Dispatcher Bar inside Module 5
    draw_box(ax, 49.4, 42.8, 45.5, 6.8, title="FLEAMPolicyEngine — MPM / DPM Dispatcher",
             lines=["Live: record_flow(Src IP, 60s window)   |   CSV: analyze_batch_dataframe()"],
             title_size=11.0, line_size=9.1, zorder=4)

    # 5b. Parallel Analysis Modules (middle inside Box 5)
    draw_box(ax, 49.4, 24.8, 21.8, 13.5, title="Repeat Offender Tracker",
             lines=["Sliding 60s Window per IP", "LOW (1) | SUSPICIOUS (2)", "CRITICAL (>= 3 Attacks)"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_box(ax, 73.1, 24.8, 21.8, 13.5, title="22-Feature Profiler",
             lines=["categorize_from_features()", "Volumetric | Heavy Payload", "Low & Slow | Asymmetric"],
             title_size=10.8, line_size=9.0, zorder=4)

    # Strictly vertical arrows 5a -> 5b
    draw_arrow(ax, 60.3, 42.6, 60.3, 38.5)
    draw_arrow(ax, 84.0, 42.6, 84.0, 38.5)

    # 5c. Threat Report & Policy Action (bottom inside Box 5)
    draw_box(ax, 49.4, 7.6, 21.8, 12.6, title="ThreatReport Builder",
             lines=["IP, Count, Avg Confidence", "Category & Signature", "mitigation_rule String"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_box(ax, 73.1, 7.6, 21.8, 12.6, title="Mitigation Trigger",
             lines=["Auto-Block (>= 3 in 60s)", "15s Alert Cooldown", "Console Banner + Beep"],
             title_size=10.8, line_size=9.0, zorder=4)

    # Strictly vertical arrows 5b -> 5c + horizontal connector
    draw_arrow(ax, 60.3, 24.6, 60.3, 20.4)
    draw_arrow(ax, 84.0, 24.6, 84.0, 20.4)
    draw_arrow(ax, 71.4, 13.9, 72.9, 13.9)

    # =========================================================================
    # LEFT SIDE OF ROW 2: 6. OS FIREWALL ENFORCEMENT & 7. WEB DASHBOARD
    # =========================================================================

    # 6. OS FIREWALL ENFORCEMENT (x=3.2..43.0, y=31.0..54.5)
    draw_box(ax, 3.2, 31.0, 39.8, 23.5, title="  6. OS FIREWALL QUARANTINE",
             bg="#f9fafb", header_band=True, title_size=11.6, zorder=2)
    draw_lock_icon(ax, 5.1, 52.75, w=1.25, h=1.45)
    draw_box(ax, 4.6, 32.8, 18.0, 14.5, title="Kernel Rule Exec",
             lines=["apply_os_firewall_rule()", "Win: netsh advfirewall", "Linux: iptables -A INPUT"],
             title_size=10.5, line_size=8.9, zorder=4)
    draw_box(ax, 24.0, 32.8, 17.6, 14.5, title="Quarantine State",
             lines=["Skip 127.0.0.1 / ::1", "block_ip() / unblock_ip()", "blocked_devices Map"],
             title_size=10.5, line_size=8.9, zorder=4)
    draw_arrow(ax, 22.8, 40.0, 23.8, 40.0)

    # Arrow Box 5 -> Box 6 (Auto / Manual Block)
    draw_arrow(ax, 47.3, 41.0, 43.2, 41.0, label="Block IP", label_offset=(0, 2.0))

    # Quarantine Feedback Loop: Box 6 -> Box 4 through clear channel y=58.5 (zero crossings!)
    ax.plot([36.0, 36.0, 82.0, 82.0], [54.7, 58.5, 58.5, 62.3], color="#111827", lw=1.7, ls="--", zorder=5)
    draw_arrow(ax, 82.0, 61.3, 82.0, 62.3, lw=1.7)
    ax.text(59.0, 58.5, "Active Blocked IPs (Skip Sniffed & Logged Flows)",
            ha="center", va="center", color="#000000", fontsize=9.0, weight="bold",
            bbox=dict(boxstyle="square,pad=0.18", facecolor="#ffffff", edgecolor="none"), zorder=6)

    # 7. WEB DASHBOARD & FASTAPI (x=3.2..43.0, y=6.0..26.0)
    draw_box(ax, 3.2, 6.0, 39.8, 20.0, title="  7. WEB DASHBOARD & API (FastAPI + SSE)",
             bg="#f9fafb", header_band=True, title_size=11.4, zorder=2)
    draw_chart_icon(ax, 5.1, 24.25, w=1.6, h=1.35)
    draw_box(ax, 4.4, 7.6, 12.2, 12.0, title="REST API",
             lines=["/api/predict-csv", "/api/live/start|stop", "/api/block|unblock"],
             title_size=10.2, line_size=8.4, zorder=4)
    draw_box(ax, 17.4, 7.6, 12.0, 12.0, title="SSE Stream",
             lines=["/api/live/stream", "Flow Queue (500)", "Repeat Alerts"],
             title_size=10.2, line_size=8.4, zorder=4)
    draw_box(ax, 30.2, 7.6, 11.4, 12.0, title="Browser UI",
             lines=["Quarantine Table", "Offender Profiles", "Block/Unblock"],
             title_size=10.2, line_size=8.4, zorder=4)

    # Arrow Box 5 -> Box 7 (Threat Reports & Telemetry)
    draw_arrow(ax, 47.3, 15.5, 43.2, 15.5, label="Threats", label_offset=(0, 2.0))

    # Bidirectional Arrow Box 6 <-> Box 7 (Manual Block / Unblock Control)
    draw_arrow(ax, 23.1, 26.2, 23.1, 30.8, label="Block / Unblock API", label_offset=(7.1, 0), style="<|-|>")

    # Clean footer caption below outer frame
    ax.text(50, 2.2, "Strictly Read-Only Inference: Model weights & StandardScaler are never modified during live capture or CSV prediction (compile=False)",
            ha="center", va="center", color="#111827", fontsize=9.8, weight="bold")

    plt.tight_layout()
    plt.savefig(PNG_OUT, dpi=220, facecolor="#ffffff", edgecolor="none")
    plt.savefig(SVG_OUT, format="svg", facecolor="#ffffff", edgecolor="none")
    plt.close()
    print(f"[OK] Generated {PNG_OUT} and {SVG_OUT}")


if __name__ == "__main__":
    create_live_architecture()
