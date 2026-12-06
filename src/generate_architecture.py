"""
Generates a minimal, ultra-clean, concise architecture diagram (PNG & SVG).
Design Principles:
- Minimal text: Only high-level concise titles (no long bullet lists).
- Big, punchy, bold typography inside small, compact boxes.
- Zero intersecting lines through boxes (strictly orthogonal clean channels).
- High contrast, elegant minimal colors (monochrome slate + subtle accents).
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PNG_OUT = os.path.join(DOCS_DIR, "architecture_diagram.png")
SVG_OUT = os.path.join(DOCS_DIR, "architecture_diagram.svg")

def create_architecture():
    fig = plt.figure(figsize=(18, 10.5), dpi=220)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # Clean white background
    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")

    # Clean Minimal Title
    ax.text(50, 96.5, "FEDERATED FRAUD & DDoS DETECTION ENGINE", 
            ha="center", va="center", color="#0f172a", fontsize=22, weight="bold")
    ax.text(50, 93.6, "System Architecture: Dynamic Federated Training + Attacker-Centric Mitigation", 
            ha="center", va="center", color="#475569", fontsize=12, weight="bold")

    # Small Box with Large, Bold, Punchy Text
    def draw_box(x, y, w, h, title, subtitle=None, bg="#ffffff", border="#0f172a", title_color="#0f172a", sub_color="#475569", title_size=13, sub_size=10):
        rect = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.2,rounding_size=0.6",
            facecolor=bg, edgecolor=border, linewidth=1.8, zorder=3
        )
        ax.add_patch(rect)

        if subtitle:
            ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                    color=title_color, fontsize=title_size, weight="bold", zorder=4)
            ax.text(x + w / 2, y + h * 0.28, subtitle, ha="center", va="center",
                    color=sub_color, fontsize=sub_size, weight="bold", zorder=4)
        else:
            ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                    color=title_color, fontsize=title_size, weight="bold", zorder=4)

    # Clean Arrow Helper (Never passes inside boxes)
    def draw_arrow(x1, y1, x2, y2, color="#0f172a", lw=1.8, label=None, label_pos=(0.5, 0.5)):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=14),
            zorder=5
        )
        if label:
            lx = x1 + (x2 - x1) * label_pos[0]
            ly = y1 + (y2 - y1) * label_pos[1]
            ax.text(lx, ly, label, ha="center", va="center", color="#0f172a",
                    fontsize=9.5, weight="bold", backgroundcolor="#ffffff", zorder=6)

    # =========================================================================
    # SECTION 1: FEDERATED LEARNING PIPELINE (TOP ROW)
    # =========================================================================
    panel1 = patches.FancyBboxPatch(
        (4, 55), 92, 35,
        boxstyle="round,pad=0.4,rounding_size=0.8",
        facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.4, zorder=1
    )
    ax.add_patch(panel1)
    ax.text(6, 87.5, "1. FEDERATED LEARNING & FINE-TUNING", color="#0f172a", fontsize=13, weight="bold")

    # Ingestion Data Box
    draw_box(6, 73, 13, 8.5, "TRAINING DATA", "22 Flow Features", border="#334155")

    # Dynamic Edge Clients (Client 1 ... Client K)
    draw_box(24, 73, 11, 8.5, "CLIENT 1", "Non-IID Shard", border="#2563eb", title_color="#1d4ed8")
    draw_box(37, 73, 11, 8.5, "CLIENT 2", "Non-IID Shard", border="#2563eb", title_color="#1d4ed8")
    
    ax.text(50.5, 77.25, "• • •", ha="center", va="center", color="#64748b", fontsize=18, weight="bold", zorder=4)
    
    draw_box(53, 73, 11, 8.5, "CLIENT K", "Non-IID Shard", border="#2563eb", title_color="#1d4ed8")

    draw_arrow(19, 77.25, 24, 77.25, label="Split (--clients K)", label_pos=(0.5, 1.4))

    # FedAvg Server Aggregator Box
    draw_box(32, 57.5, 26, 8.5, "FedAvg AGGREGATION", "Privacy-Preserving Weights", border="#0f172a")

    draw_arrow(29.5, 73, 36, 66)
    draw_arrow(42.5, 73, 44.5, 66)
    draw_arrow(58.5, 73, 52, 66)

    # Exported Global Model Box
    draw_box(72, 66, 22, 14, "GLOBAL MODEL", "global_model.keras\n& scaler.pkl", border="#15803d", title_color="#15803d", title_size=14, sub_size=11)

    draw_arrow(58, 61.75, 72, 70, label="Save Model", label_pos=(0.4, 0.6))

    # Fine-Tuning Loop around top clear channel (No intersecting boxes)
    ax.plot([72, 12.5, 12.5], [80, 84, 81.5], color="#2563eb", lw=1.8, linestyle="--", zorder=5)
    draw_arrow(12.5, 83, 12.5, 81.5, color="#2563eb", lw=1.8)
    ax.text(42, 85.2, "Fine-Tuning Loop (Warm-Start from Global Model)",
            ha="center", va="center", color="#1d4ed8", fontsize=9.5, weight="bold", backgroundcolor="#f8fafc", zorder=6)

    # =========================================================================
    # SECTION 2: LIVE DETECTION & MITIGATION (BOTTOM ROW)
    # =========================================================================
    panel2 = patches.FancyBboxPatch(
        (4, 5), 92, 45,
        boxstyle="round,pad=0.4,rounding_size=0.8",
        facecolor="#f8fafc", edgecolor="#cbd5e1", linewidth=1.4, zorder=1
    )
    ax.add_patch(panel2)
    ax.text(6, 47, "2. REAL-TIME DETECTION & POLICY ENGINE (FLEAM / MiTFed)", color="#0f172a", fontsize=13, weight="bold")

    # Ingress Traffic Sources
    draw_box(6, 33, 13, 6.5, "LIVE SNIFFER", "Npcap / Wi-Fi", border="#334155")
    draw_box(6, 23, 13, 6.5, "CSV UPLOAD", "Web REST API", border="#334155")

    # Ingress Drop Filter
    draw_box(24, 27, 13, 8.5, "INGRESS FILTER", "Drop Blocked IPs", border="#b91c1c", title_color="#b91c1c")
    draw_arrow(19, 36.25, 24, 33)
    draw_arrow(19, 26.25, 24, 29)

    # Feature Extractor
    draw_box(41, 27, 13, 8.5, "EXTRACTOR", "22 Features + IP", border="#334155")
    draw_arrow(37, 31.25, 41, 31.25)

    # Read-Only Inference
    draw_box(58, 27, 13, 8.5, "INFERENCE", "Read-Only (No Drift)", border="#15803d", title_color="#15803d")
    draw_arrow(54, 31.25, 58, 31.25)

    # Feed weights from Global Model down into Inference
    draw_arrow(81, 66, 64.5, 35.5, color="#15803d", lw=1.8, label="Load Weights", label_pos=(0.4, 0.4))

    # FLEAM Policy Engine
    draw_box(75, 26, 19, 10.5, "FLEAM POLICY", "Device Tracker (60s)", border="#6b21a8", title_color="#6b21a8", title_size=13.5, sub_size=10.5)
    draw_arrow(71, 31.25, 75, 31.25, label="DDoS Alert", label_pos=(0.5, 0.7))

    # 3 Clear, Minimal Output Boxes (Routed cleanly with zero box crossings)
    # 1. Behavioral Classification
    draw_box(6, 8, 25, 10, "BEHAVIORAL PROFILE", "Volumetric / Heavy / Low & Slow", border="#334155", title_size=12, sub_size=9.5)

    # 2. OS Firewall Action
    draw_box(37, 8, 26, 10, "FIREWALL DROP", "netsh / iptables Kernel Rule", border="#b91c1c", title_color="#b91c1c", title_size=12.5, sub_size=9.5)

    # 3. Web Dashboard
    draw_box(69, 8, 25, 10, "WEB DASHBOARD", "Quarantined IPs & Live Controls", border="#0f172a", title_size=12, sub_size=9.5)

    # Non-intersecting routes from Policy Engine down to the 3 outcomes
    # Route to Outcome 1 (Left): runs along clear horizontal space
    ax.plot([75, 18.5, 18.5], [28.5, 28.5, 18], color="#334155", lw=1.5, zorder=5)
    draw_arrow(18.5, 19, 18.5, 18, color="#334155", lw=1.5)

    # Route to Outcome 2 (Center Firewall): drops directly down
    draw_arrow(81, 26, 50, 18, color="#b91c1c", lw=1.8, label="Auto-Block", label_pos=(0.4, 0.4))

    # Route to Outcome 3 (Right Web UI): drops directly down
    draw_arrow(88, 26, 81.5, 18, color="#0f172a", lw=1.8, label="Live Feed", label_pos=(0.5, 0.5))

    # Ingress Drop Feedback: routes from Firewall back to Ingress Filter
    ax.plot([37, 30.5, 30.5], [13, 13, 27], color="#b91c1c", lw=1.6, linestyle="--", zorder=5)
    draw_arrow(30.5, 25.5, 30.5, 27, color="#b91c1c", lw=1.6)
    ax.text(30.5, 20.5, "Drop at Ingress", ha="center", va="center", color="#b91c1c", fontsize=8.5, weight="bold", backgroundcolor="#f8fafc", zorder=6)

    plt.tight_layout()
    plt.savefig(PNG_OUT, dpi=220, facecolor="#ffffff", edgecolor="none")
    plt.savefig(SVG_OUT, format="svg", facecolor="#ffffff", edgecolor="none")
    plt.close()
    print(f"[OK] Minimal concise architecture regenerated: {PNG_OUT} and {SVG_OUT}")

if __name__ == "__main__":
    create_architecture()
