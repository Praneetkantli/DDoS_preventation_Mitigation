"""
Generates a complete, publication-style monochrome architecture diagram (PNG & SVG)
combining the full templates of training_architecture_diagram and live_architecture_diagram:
- Nested module containers with monochrome header-band icons
- Compact boxes with extra-large, bold typography fitted cleanly inside
- Strictly orthogonal, non-intersecting connector arrows

Outputs:
- docs/combined_architecture_diagram.png
- docs/combined_architecture_diagram.svg
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PNG_OUT = os.path.join(DOCS_DIR, "combined_architecture_diagram.png")
SVG_OUT = os.path.join(DOCS_DIR, "combined_architecture_diagram.svg")


# ── Minimal Monochrome Header Icons ───────────────────────────────────────────

def draw_db_icon(ax, cx, cy, w=1.4, h=1.5):
    ell_h = h * 0.28
    ax.add_patch(patches.Rectangle((cx - w / 2, cy - h / 2 + ell_h / 2), w, h - ell_h,
                                   facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6))
    ax.add_patch(patches.Ellipse((cx, cy + h / 2 - ell_h / 2), w, ell_h,
                                 facecolor="#d1d5db", edgecolor="#111827", lw=1.3, zorder=7))
    ax.add_patch(patches.Arc((cx, cy - h / 2 + ell_h / 2), w, ell_h, theta1=180, theta2=360,
                             edgecolor="#111827", lw=1.3, zorder=7))


def draw_funnel_icon(ax, cx, cy, w=1.4, h=1.4):
    pts = [
        (cx - w / 2, cy + h / 2),
        (cx + w / 2, cy + h / 2),
        (cx + w * 0.14, cy - h * 0.05),
        (cx + w * 0.14, cy - h / 2),
        (cx - w * 0.14, cy - h / 2 + h * 0.12),
        (cx - w * 0.14, cy - h * 0.05),
    ]
    ax.add_patch(patches.Polygon(pts, closed=True, facecolor="#ffffff", edgecolor="#111827", lw=1.2, zorder=6))


def draw_split_icon(ax, cx, cy, w=1.4, h=1.3):
    ax.plot([cx - w * 0.4, cx], [cy, cy], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx, cx + w * 0.4], [cy, cy + h * 0.38], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx, cx + w * 0.4], [cy, cy - h * 0.38], color="#111827", lw=1.4, zorder=6)


def draw_gear_icon(ax, cx, cy, r=0.65):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6))
    ax.add_patch(patches.Circle((cx, cy), r * 0.42, facecolor="#e5e7eb", edgecolor="#111827", lw=1.2, zorder=7))


def draw_net_icon(ax, cx, cy, r=0.68):
    ax.add_patch(patches.Circle((cx, cy), r, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6))
    ax.add_patch(patches.Ellipse((cx, cy), r * 0.95, r * 2.0, facecolor="none", edgecolor="#111827", lw=1.0, zorder=7))
    ax.plot([cx - r, cx + r], [cy, cy], color="#111827", lw=1.0, zorder=7)


def draw_shield_icon(ax, cx, cy, w=1.25, h=1.4):
    pts = [
        (cx - w / 2, cy + h * 0.42),
        (cx, cy + h * 0.55),
        (cx + w / 2, cy + h * 0.42),
        (cx + w * 0.42, cy - h * 0.12),
        (cx, cy - h * 0.55),
        (cx - w * 0.42, cy - h * 0.12),
    ]
    ax.add_patch(patches.Polygon(pts, closed=True, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6))


def draw_lock_icon(ax, cx, cy, w=1.15, h=1.3):
    ax.add_patch(patches.Rectangle((cx - w / 2, cy - h * 0.45), w, h * 0.58,
                                   facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6))
    ax.add_patch(patches.Arc((cx, cy + h * 0.13), w * 0.68, h * 0.65, theta1=0, theta2=180,
                             edgecolor="#111827", lw=1.3, zorder=6))


def draw_chart_icon(ax, cx, cy, w=1.55, h=1.25):
    ax.plot([cx - w / 2, cx - w / 2, cx + w / 2],
            [cy + h / 2, cy - h / 2, cy - h / 2], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx - w * 0.35, cx - w * 0.05, cx + w * 0.15, cx + w * 0.42],
            [cy - h * 0.22, cy + h * 0.18, cy - h * 0.05, cy + h * 0.38],
            color="#111827", lw=1.4, zorder=7)


# ── Compact Box & Orthogonal Arrow Helpers ────────────────────────────────────

def draw_box(ax, x, y, w, h, title=None, lines=None, bg="#ffffff", border="#111827",
             lw=1.8, title_size=14.0, line_size=11.6, header_band=False,
             band_h=2.7, rounding=0.35, zorder=3):
    """Compact monochrome box with large, bold typography fitted tightly inside."""
    rect = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.06,rounding_size={rounding}",
        facecolor=bg, edgecolor=border, linewidth=lw, zorder=zorder
    )
    ax.add_patch(rect)

    if header_band and title:
        bh = min(band_h, h * 0.35)
        band = patches.FancyBboxPatch(
            (x, y + h - bh), w, bh,
            boxstyle=f"round,pad=0.06,rounding_size={rounding}",
            facecolor="#e5e7eb", edgecolor=border, linewidth=lw, zorder=zorder + 1
        )
        ax.add_patch(band)
        ax.text(x + w / 2, y + h - bh / 2, title,
                ha="center", va="center", color="#000000",
                fontsize=title_size, weight="bold", zorder=zorder + 2)
        if lines:
            body_cy = y + (h - bh) / 2
            ax.text(x + w / 2, body_cy, "\n".join(lines),
                    ha="center", va="center", color="#111827",
                    fontsize=line_size, weight="bold", linespacing=1.18, zorder=zorder + 2)
    else:
        if title and lines:
            ax.text(x + w / 2, y + h * 0.70, title,
                    ha="center", va="center", color="#000000",
                    fontsize=title_size, weight="bold", zorder=zorder + 1)
            ax.text(x + w / 2, y + h * 0.26, "\n".join(lines),
                    ha="center", va="center", color="#111827",
                    fontsize=line_size, weight="bold", linespacing=1.15, zorder=zorder + 1)
        elif title:
            ax.text(x + w / 2, y + h / 2, title,
                    ha="center", va="center", color="#000000",
                    fontsize=title_size, weight="bold", zorder=zorder + 1)


def draw_arrow(ax, x1, y1, x2, y2, label=None, label_offset=(0, 0), lw=1.9,
               style="-|>", ls="-", label_bg="#ffffff", label_size=10.8, zorder=6):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle=style, color="#111827", lw=lw, linestyle=ls, mutation_scale=14),
        zorder=zorder
    )
    if label:
        mx = (x1 + x2) / 2 + label_offset[0]
        my = (y1 + y2) / 2 + label_offset[1]
        ax.text(mx, my, label, ha="center", va="center", color="#000000",
                fontsize=label_size, weight="bold",
                bbox=dict(boxstyle="square,pad=0.12", facecolor=label_bg, edgecolor="none"),
                zorder=zorder + 1)


def create_combined_architecture():
    fig = plt.figure(figsize=(24, 18.5), dpi=220)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")

    # Main Title
    ax.text(50, 98.1, "FEDERATED DDoS DETECTION — COMPLETE SYSTEM ARCHITECTURE",
            ha="center", va="center", color="#000000", fontsize=24, weight="bold")
    ax.text(50, 96.0, "Federated Non-IID Training (ddos_main.py / ddos_detector.py)   +   Live Detection, FLEAM Policy & OS Firewall (webapp/app.py / policy_engine.py)",
            ha="center", va="center", color="#374151", fontsize=13.5, weight="bold")

    # Outer IEEE Frame
    outer = patches.Rectangle((1.4, 2.5), 97.2, 91.9,
                              facecolor="#ffffff", edgecolor="#111827", linewidth=2.2, zorder=1)
    ax.add_patch(outer)

    # =========================================================================
    # TOP HALF: TRAINING ARCHITECTURE (Template from training_architecture_diagram)
    # =========================================================================

    # 1. DATA INGESTION (compact box h=16.6, y=76.2..92.8)
    draw_box(ax, 3.0, 76.2, 17.2, 16.6, title="  1. DATA INGESTION",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_db_icon(ax, 4.4, 91.45)
    draw_box(ax, 3.8, 84.6, 15.6, 4.7, title="CICIDS2017 CSV",
             lines=["load_cicids2017()"], title_size=13.6, line_size=11.6, zorder=4)
    draw_box(ax, 3.8, 77.0, 15.6, 4.7, title="Binary Labeling",
             lines=["DDoS=1 | BENIGN=0"], title_size=13.6, line_size=11.6, zorder=4)
    draw_arrow(ax, 11.6, 84.5, 11.6, 81.8, label="225,745 rows", label_offset=(4.1, 0), label_bg="#f9fafb")

    # Arrow 1 -> 2
    draw_arrow(ax, 20.4, 83.8, 24.0, 83.8, label="Raw DF", label_offset=(0, 1.5))

    # 2. PRE-PROCESSING (x=24.2..49.6, y=76.2..92.8)
    draw_box(ax, 24.2, 76.2, 25.4, 16.6, title="  2. PRE-PROCESSING",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_funnel_icon(ax, 25.8, 91.45)
    draw_box(ax, 25.0, 84.6, 23.8, 4.7, title="22 Canonical Features",
             lines=["Duration, Pkts/s, Bytes/s, IAT"], title_size=13.6, line_size=11.4, zorder=4)
    draw_box(ax, 25.0, 77.0, 11.4, 4.7, title="Noise Clean",
             lines=["±inf->0, f32"], title_size=13.0, line_size=11.2, zorder=4)
    draw_box(ax, 37.4, 77.0, 11.4, 4.7, title="Scaling",
             lines=["StandardScaler"], title_size=13.0, line_size=11.2, zorder=4)
    draw_arrow(ax, 30.7, 84.5, 30.7, 81.8)
    draw_arrow(ax, 36.5, 79.35, 37.3, 79.35)

    # Arrow 2 -> 3
    draw_arrow(ax, 49.8, 83.8, 53.4, 83.8, label="X, y", label_offset=(0, 1.5))

    # 3. SPLIT & PARTITION (x=53.6..76.0, y=76.2..92.8)
    draw_box(ax, 53.6, 76.2, 22.4, 16.6, title="  3. SPLIT & PARTITION",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_split_icon(ax, 55.1, 91.45)
    draw_box(ax, 54.4, 84.6, 20.8, 4.7, title="Stratified Split",
             lines=["80% Train | 20% Test"], title_size=13.6, line_size=11.5, zorder=4)
    draw_box(ax, 54.4, 77.0, 20.8, 4.7, title="Client Partition",
             lines=["Non-IID (90->10%) | K"], title_size=13.6, line_size=11.5, zorder=4)
    draw_arrow(ax, 64.8, 84.5, 64.8, 81.8, label="X_train", label_offset=(3.2, 0), label_bg="#f9fafb")

    # 4. MODEL INIT (x=79.6..97.0, y=76.2..92.8)
    draw_box(ax, 79.6, 76.2, 17.4, 16.6, title="  4. MODEL INIT",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_gear_icon(ax, 81.3, 91.45)
    draw_box(ax, 80.4, 84.6, 15.8, 4.7, title="DNN (4,097)",
             lines=["22-64-Dr-32-16-1"], title_size=13.4, line_size=11.4, zorder=4)
    draw_box(ax, 80.4, 77.0, 15.8, 4.7, title="Mode & Rnd 0",
             lines=["FineTune | Scratch"], title_size=13.4, line_size=11.4, zorder=4)
    draw_arrow(ax, 88.3, 84.5, 88.3, 81.8)

    # 5. FEDERATED AVERAGING LOOP (x=46.6..97.0, y=52.2..72.2)
    draw_box(ax, 46.6, 52.2, 50.4, 20.0, title="5. FEDERATED AVERAGING LOOP (R ROUNDS — FedAvg)",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.2, zorder=2)

    # Connectors Row 1 -> Box 5
    draw_arrow(ax, 64.8, 76.0, 64.8, 72.4, label="K Shards & X_test", label_offset=(-5.8, 0.0))
    draw_arrow(ax, 88.3, 76.0, 88.3, 72.4, label="W^(0)", label_offset=(2.8, 0.0))

    # 5a. Broadcast Bar
    draw_box(ax, 48.0, 65.4, 41.6, 3.0, title="Global Server Broadcast W^(t) -> K Clients",
             title_size=12.6, zorder=4)

    # 5b. Clients (compact boxes)
    draw_box(ax, 48.0, 58.8, 12.0, 4.7, title="Client 1", lines=["local_train()"],
             title_size=12.8, line_size=11.0, zorder=4)
    draw_box(ax, 61.0, 58.8, 12.0, 4.7, title="Client 2", lines=["local_train()"],
             title_size=12.8, line_size=11.0, zorder=4)
    ax.text(74.4, 61.15, "• • •", ha="center", va="center", color="#111827", fontsize=16, weight="bold", zorder=5)
    draw_box(ax, 75.8, 58.8, 12.0, 4.7, title="Client K", lines=["local_train()"],
             title_size=12.8, line_size=11.0, zorder=4)

    draw_arrow(ax, 54.0, 65.2, 54.0, 63.7)
    draw_arrow(ax, 67.0, 65.2, 67.0, 63.7)
    draw_arrow(ax, 81.8, 65.2, 81.8, 63.7)

    # 5c. FedAvg & Round Eval
    draw_box(ax, 48.0, 53.0, 23.8, 4.2, title="FedAvg: Sum(n_k/N * W_k)",
             title_size=12.2, zorder=4)
    draw_box(ax, 72.8, 53.0, 16.8, 4.2, title="Round Eval (X_test)",
             title_size=12.2, zorder=4)

    draw_arrow(ax, 54.0, 58.6, 54.0, 57.4)
    draw_arrow(ax, 67.0, 58.6, 67.0, 57.4)
    draw_arrow(ax, 81.8, 58.6, 81.8, 57.4)
    draw_arrow(ax, 72.0, 55.1, 72.6, 55.1)

    # Round loop-back inside Box 5 right channel
    ax.plot([89.8, 93.8, 93.8, 89.8], [55.1, 55.1, 66.9, 66.9], color="#111827", lw=1.9, ls="--", zorder=5)
    draw_arrow(ax, 90.8, 66.9, 89.8, 66.9, lw=1.9)
    ax.text(93.8, 61.0, "1..R", ha="center", va="center", color="#000000",
            fontsize=11.0, weight="bold",
            bbox=dict(boxstyle="square,pad=0.14", facecolor="#f9fafb", edgecolor="none"), zorder=6)

    # 6. FINAL EVALUATION (x=3.0..42.4, y=62.8..72.2)
    draw_box(ax, 3.0, 62.8, 39.4, 9.4, title="  6. FINAL EVALUATION",
             bg="#f9fafb", header_band=True, band_h=2.5, title_size=13.2, zorder=2)
    draw_chart_icon(ax, 4.7, 70.95)
    draw_box(ax, 3.8, 63.6, 18.6, 4.9, title="Test Metrics",
             lines=["Acc, Prec, Rec, F1, AUC"], title_size=12.8, line_size=10.8, zorder=4)
    draw_box(ax, 23.4, 63.6, 18.2, 4.9, title="Local vs Global",
             lines=["Clients 1..K vs Global"], title_size=12.8, line_size=10.8, zorder=4)
    draw_arrow(ax, 22.6, 66.05, 23.2, 66.05)

    # Arrow Box 5 -> Box 6
    draw_arrow(ax, 46.4, 67.5, 42.6, 67.5, label="W^(R)", label_offset=(0, 1.5))

    # 7. EXPORTED ARTIFACTS (x=3.0..42.4, y=52.2..60.4)
    draw_box(ax, 3.0, 52.2, 39.4, 8.2, title="7. EXPORTED ARTIFACTS",
             bg="#f9fafb", header_band=True, band_h=2.4, title_size=13.2, zorder=2)
    draw_box(ax, 3.8, 52.9, 13.0, 4.4, title="Models",
             lines=[".keras / .h5"], title_size=12.6, line_size=10.8, zorder=4)
    draw_box(ax, 17.6, 52.9, 10.4, 4.4, title="Scaler",
             lines=["scaler.pkl"], title_size=12.6, line_size=10.8, zorder=4)
    draw_box(ax, 28.8, 52.9, 12.8, 4.4, title="Plots",
             lines=["conv / roc.png"], title_size=12.6, line_size=10.8, zorder=4)

    # Arrow Box 6 -> Box 7
    draw_arrow(ax, 22.7, 62.6, 22.7, 60.6, label="Save", label_offset=(2.8, 0.0))

    # =========================================================================
    # BRIDGE CORRIDOR (y=46.6..52.2): PHASE 1 ARTIFACTS -> PHASE 2 INFERENCE
    # =========================================================================
    ax.plot([16.5, 16.5, 64.6, 64.6], [52.0, 49.4, 49.4, 46.5], color="#111827", lw=2.1, ls="-", zorder=6)
    draw_arrow(ax, 64.6, 47.4, 64.6, 46.5, lw=2.1)
    ax.text(40.5, 49.4, "Deploy Trained Artifacts: global_model.keras / .h5 + scaler.pkl (Read-Only)",
            ha="center", va="center", color="#000000", fontsize=11.6, weight="bold",
            bbox=dict(boxstyle="square,pad=0.18", facecolor="#ffffff", edgecolor="#111827", lw=1.1), zorder=7)

    # =========================================================================
    # BOTTOM HALF: LIVE & MITIGATION ARCHITECTURE (Template from live_architecture_diagram)
    # =========================================================================

    # 8. TRAFFIC INGESTION (x=3.0..20.4, y=29.6..46.3)
    draw_box(ax, 3.0, 29.6, 17.4, 16.7, title="  8. INGESTION",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_net_icon(ax, 4.4, 44.95)
    draw_box(ax, 3.8, 38.0, 15.8, 4.7, title="Live Sniffer",
             lines=["Npcap -> traffic.pcap"], title_size=13.2, line_size=11.0, zorder=4)
    draw_box(ax, 3.8, 30.4, 15.8, 4.7, title="Batch CSV & CLI",
             lines=["/predict-csv | CLI"], title_size=13.2, line_size=11.0, zorder=4)

    # Parallel Arrows 8 -> 9
    draw_arrow(ax, 20.6, 40.35, 24.0, 40.35, label="Pkts", label_offset=(0, 1.4))
    draw_arrow(ax, 20.6, 32.75, 24.0, 32.75, label="CSV", label_offset=(0, 1.4))

    # 9. FLOW & INPUT PREP (x=24.2..49.6, y=29.6..46.3)
    draw_box(ax, 24.2, 29.6, 25.4, 16.7, title="  9. FLOW & INPUT PREP",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_funnel_icon(ax, 25.8, 44.95)
    draw_box(ax, 25.0, 38.0, 23.8, 4.7, title="Grouping / Validation",
             lines=["extract_features_inline() | CSV"], title_size=13.2, line_size=11.0, zorder=4)
    draw_box(ax, 25.0, 30.4, 11.4, 4.7, title="22 Features",
             lines=["Dur, Rate, IAT"], title_size=12.8, line_size=11.0, zorder=4)
    draw_box(ax, 37.4, 30.4, 11.4, 4.7, title="Metadata",
             lines=["Src/Dst IP, TS"], title_size=12.8, line_size=11.0, zorder=4)
    draw_arrow(ax, 30.7, 37.9, 30.7, 35.3)
    draw_arrow(ax, 43.1, 37.9, 43.1, 35.3)

    # Arrow 9 -> 10
    draw_arrow(ax, 49.8, 38.4, 53.3, 38.4, label="df_flows", label_offset=(0, 1.5))

    # 10. READ-ONLY INFERENCE (x=53.5..75.7, y=29.6..46.3)
    draw_box(ax, 53.5, 29.6, 22.2, 16.7, title="  10. READ-ONLY INFER",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_gear_icon(ax, 55.1, 44.95)
    draw_box(ax, 54.3, 38.0, 20.6, 4.7, title="Load Strict (No Fit)",
             lines=[".keras/.h5 + scaler.pkl"], title_size=13.2, line_size=11.2, zorder=4)
    draw_box(ax, 54.3, 30.4, 20.6, 4.7, title="Predict & Classify",
             lines=["0.80 Live | 0.50 CSV"], title_size=13.2, line_size=11.2, zorder=4)
    draw_arrow(ax, 64.6, 37.9, 64.6, 35.3, label="X_scaled", label_offset=(3.5, 0), label_bg="#f9fafb")

    # Arrow 10 -> 11
    draw_arrow(ax, 75.9, 38.4, 79.4, 38.4, label="Verdict", label_offset=(0, 1.5))

    # 11. FLOW FILTER (x=79.6..97.0, y=29.6..46.3)
    draw_box(ax, 79.6, 29.6, 17.4, 16.7, title="  11. FLOW FILTER",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.4, zorder=2)
    draw_shield_icon(ax, 81.3, 44.95)
    draw_box(ax, 80.4, 38.0, 15.8, 4.7, title="Blocked Check",
             lines=["is_ip_blocked(Src)"], title_size=13.0, line_size=11.0, zorder=4)
    draw_box(ax, 80.4, 30.4, 15.8, 4.7, title="CSV Storage",
             lines=["live_dataset.csv"], title_size=13.0, line_size=11.0, zorder=4)
    draw_arrow(ax, 88.3, 37.9, 88.3, 35.3, label="Allowed", label_offset=(3.2, 0), label_bg="#f9fafb")

    # 12. FLEAM POLICY ENGINE (x=46.6..97.0, y=3.6..24.8)
    draw_box(ax, 46.6, 3.6, 50.4, 21.2, title="12. FLEAM POLICY ENGINE (src/policy_engine.py)",
             bg="#f9fafb", header_band=True, band_h=2.7, title_size=13.2, zorder=2)

    # Connector 11 -> 12
    draw_arrow(ax, 88.3, 29.4, 88.3, 25.0, label="Active Flows", label_offset=(4.9, 0.0))

    # 12a. Dispatcher
    draw_box(ax, 48.0, 18.2, 47.6, 3.1, title="record_flow(Src IP, 60s)   |   analyze_batch_dataframe()",
             title_size=12.4, zorder=4)

    # 12b. Parallel Trackers
    draw_box(ax, 48.0, 11.4, 23.0, 5.2, title="Offender Tracker",
             lines=["60s Window | CRIT >= 3"], title_size=12.8, line_size=11.0, zorder=4)
    draw_box(ax, 72.6, 11.4, 23.0, 5.2, title="22-Feature Profiler",
             lines=["Volumetric | Heavy | Slow"], title_size=12.8, line_size=11.0, zorder=4)

    draw_arrow(ax, 59.5, 18.0, 59.5, 16.8)
    draw_arrow(ax, 84.1, 18.0, 84.1, 16.8)

    # 12c. Output & Trigger
    draw_box(ax, 48.0, 4.6, 23.0, 5.2, title="ThreatReport Builder",
             lines=["IP, Count, Cat & Rule"], title_size=12.8, line_size=11.0, zorder=4)
    draw_box(ax, 72.6, 4.6, 23.0, 5.2, title="Mitigation Trigger",
             lines=["Auto-Block | 15s Alert"], title_size=12.8, line_size=11.0, zorder=4)

    draw_arrow(ax, 59.5, 11.2, 59.5, 10.0)
    draw_arrow(ax, 84.1, 11.2, 84.1, 10.0)
    draw_arrow(ax, 71.2, 7.2, 72.4, 7.2)

    # 13. OS FIREWALL QUARANTINE (x=3.0..42.4, y=14.8..24.8)
    draw_box(ax, 3.0, 14.8, 39.4, 10.0, title="  13. OS FIREWALL QUARANTINE",
             bg="#f9fafb", header_band=True, band_h=2.5, title_size=13.2, zorder=2)
    draw_lock_icon(ax, 4.7, 23.55)
    draw_box(ax, 3.8, 15.6, 18.4, 5.4, title="Kernel Rule Exec",
             lines=["netsh | iptables -A"], title_size=12.8, line_size=11.0, zorder=4)
    draw_box(ax, 23.4, 15.6, 18.2, 5.4, title="Quarantine State",
             lines=["Skip 127.0.0.1 | Map"], title_size=12.8, line_size=11.0, zorder=4)
    draw_arrow(ax, 22.4, 18.3, 23.2, 18.3)

    # Arrow 12 -> 13
    draw_arrow(ax, 46.4, 19.8, 42.6, 19.8, label="Block", label_offset=(0, 1.5))

    # Quarantine Feedback Loop: Box 13 -> Box 11 in clear corridor y=27.2
    ax.plot([36.0, 36.0, 82.2, 82.2], [25.0, 27.2, 27.2, 29.4], color="#111827", lw=1.9, ls="--", zorder=6)
    draw_arrow(ax, 82.2, 28.4, 82.2, 29.4, lw=1.9)
    ax.text(59.1, 27.2, "Active Blocked IPs (Skip Sniffed & Logged Flows)",
            ha="center", va="center", color="#000000", fontsize=10.8, weight="bold",
            bbox=dict(boxstyle="square,pad=0.14", facecolor="#ffffff", edgecolor="none"), zorder=7)

    # 14. WEB DASHBOARD & API (x=3.0..42.4, y=3.6..12.4)
    draw_box(ax, 3.0, 3.6, 39.4, 8.8, title="  14. WEB DASHBOARD & API (FastAPI + SSE)",
             bg="#f9fafb", header_band=True, band_h=2.5, title_size=12.8, zorder=2)
    draw_chart_icon(ax, 4.7, 11.15)
    draw_box(ax, 3.8, 4.3, 12.4, 4.7, title="REST API",
             lines=["csv|live|block"], title_size=12.4, line_size=10.6, zorder=4)
    draw_box(ax, 17.0, 4.3, 12.2, 4.7, title="SSE Stream",
             lines=["/api/live/stream"], title_size=12.4, line_size=10.6, zorder=4)
    draw_box(ax, 30.0, 4.3, 11.6, 4.7, title="Browser UI",
             lines=["Quarantine HUD"], title_size=12.4, line_size=10.6, zorder=4)

    # Arrow 12 -> 14
    draw_arrow(ax, 46.4, 7.8, 42.6, 7.8, label="Threats", label_offset=(0, 1.5))

    # Bidirectional Arrow 13 <-> 14
    draw_arrow(ax, 22.7, 12.6, 22.7, 14.6, label="Block / Unblock API", label_offset=(7.8, 0.0), style="<|-|>")

    # Footer Note
    ax.text(50, 1.2, "End-to-End Pipeline: Privacy-Preserving Non-IID FedAvg Training  ->  Read-Only Inference  ->  FLEAM Behavioral Mitigation & OS Firewall Blocking",
            ha="center", va="center", color="#111827", fontsize=11.8, weight="bold")

    plt.tight_layout()
    plt.savefig(PNG_OUT, dpi=220, facecolor="#ffffff", edgecolor="none")
    plt.savefig(SVG_OUT, format="svg", facecolor="#ffffff", edgecolor="none")
    plt.close()
    print(f"[OK] Generated {PNG_OUT} and {SVG_OUT}")


if __name__ == "__main__":
    create_combined_architecture()
