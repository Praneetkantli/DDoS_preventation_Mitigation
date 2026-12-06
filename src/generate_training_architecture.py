"""
Generates a detailed, publication-style monochrome architecture diagram (PNG & SVG)
specifically for the Federated Learning Training Pipeline (src/ddos_main.py & src/ddos_detector.py).

Outputs (new files; does not modify existing architecture_diagram.*):
- docs/training_architecture_diagram.png
- docs/training_architecture_diagram.svg
"""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

DOCS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "docs"))
PNG_OUT = os.path.join(DOCS_DIR, "training_architecture_diagram.png")
SVG_OUT = os.path.join(DOCS_DIR, "training_architecture_diagram.svg")


def draw_db_icon(ax, cx, cy, w=1.7, h=1.9):
    """Minimal monochrome database cylinder icon."""
    ell_h = h * 0.28
    rect = patches.Rectangle((cx - w / 2, cy - h / 2 + ell_h / 2), w, h - ell_h,
                             facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    ax.add_patch(rect)
    top = patches.Ellipse((cx, cy + h / 2 - ell_h / 2), w, ell_h,
                          facecolor="#d1d5db", edgecolor="#111827", lw=1.3, zorder=7)
    bot = patches.Arc((cx, cy - h / 2 + ell_h / 2), w, ell_h, theta1=180, theta2=360,
                      edgecolor="#111827", lw=1.3, zorder=7)
    ax.add_patch(top)
    ax.add_patch(bot)


def draw_funnel_icon(ax, cx, cy, w=1.7, h=1.7):
    """Minimal monochrome filter/preprocessing funnel icon."""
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


def draw_chart_icon(ax, cx, cy, w=1.9, h=1.6):
    """Minimal monochrome line chart icon."""
    ax.plot([cx - w / 2, cx - w / 2, cx + w / 2],
            [cy + h / 2, cy - h / 2, cy - h / 2], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx - w * 0.35, cx - w * 0.05, cx + w * 0.15, cx + w * 0.42],
            [cy - h * 0.22, cy + h * 0.18, cy - h * 0.05, cy + h * 0.38],
            color="#111827", lw=1.4, zorder=7)


def draw_split_icon(ax, cx, cy, w=1.7, h=1.6):
    """Minimal monochrome split/branch icon."""
    ax.plot([cx - w * 0.4, cx], [cy, cy], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx, cx + w * 0.4], [cy, cy + h * 0.38], color="#111827", lw=1.4, zorder=6)
    ax.plot([cx, cx + w * 0.4], [cy, cy - h * 0.38], color="#111827", lw=1.4, zorder=6)


def draw_gear_icon(ax, cx, cy, r=0.75):
    """Minimal monochrome model/gear icon."""
    c1 = patches.Circle((cx, cy), r, facecolor="#ffffff", edgecolor="#111827", lw=1.3, zorder=6)
    c2 = patches.Circle((cx, cy), r * 0.42, facecolor="#e5e7eb", edgecolor="#111827", lw=1.2, zorder=7)
    ax.add_patch(c1)
    ax.add_patch(c2)


def draw_box(ax, x, y, w, h, title=None, lines=None, bg="#ffffff", border="#111827",
             lw=1.7, title_size=12.0, line_size=9.8, header_band=False, rounding=0.45, zorder=3):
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
                    fontsize=line_size, weight="bold", linespacing=1.35, zorder=zorder + 2)
    else:
        if title and lines:
            ax.text(x + w / 2, y + h * 0.72, title,
                    ha="center", va="center", color="#000000",
                    fontsize=title_size, weight="bold", zorder=zorder + 1)
            ax.text(x + w / 2, y + h * 0.31, "\n".join(lines),
                    ha="center", va="center", color="#111827",
                    fontsize=line_size, weight="bold", linespacing=1.28, zorder=zorder + 1)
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
                fontsize=9.2, weight="bold",
                bbox=dict(boxstyle="square,pad=0.18", facecolor="#ffffff", edgecolor="none"),
                zorder=zorder + 1)


def create_training_architecture():
    fig = plt.figure(figsize=(20, 11.5), dpi=220)
    ax = fig.add_subplot(111)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    fig.patch.set_facecolor("#ffffff")
    ax.set_facecolor("#ffffff")

    # Main Title above frame
    ax.text(50, 96.8, "FEDERATED DDoS DETECTION — DETAILED TRAINING ARCHITECTURE",
            ha="center", va="center", color="#000000", fontsize=19.5, weight="bold")
    ax.text(50, 94.0, "src/ddos_main.py  |  src/ddos_detector.py  (CICIDS2017 · Non-IID FedAvg · Continual Fine-Tuning)",
            ha="center", va="center", color="#374151", fontsize=11.5, weight="bold")

    # Outer IEEE-style bounding frame (leaves room at y=0..2.8 for footer caption if outside, or put footer inside)
    outer = patches.Rectangle((1.6, 4.2), 96.8, 87.6,
                              facecolor="#ffffff", edgecolor="#111827", linewidth=2.0, zorder=1)
    ax.add_patch(outer)

    # =========================================================================
    # ROW 1 (TOP: LEFT -> RIGHT) — INGESTION, PRE-PROCESSING, PARTITION, INIT
    # =========================================================================

    # 1. DATA INGESTION & LABELING (x=3.2..20.4, y=62..89.5)
    draw_box(ax, 3.2, 62.0, 17.2, 27.5, title="  1. DATA INGESTION",
             bg="#f9fafb", header_band=True, title_size=11.5, zorder=2)
    draw_db_icon(ax, 4.7, 87.75, w=1.4, h=1.6)
    draw_box(ax, 4.4, 76.2, 14.8, 8.2, title="CICIDS2017 CSV",
             lines=["load_cicids2017()", "Strip Cols & Labels"],
             title_size=11.2, line_size=9.3, zorder=4)
    draw_box(ax, 4.4, 63.6, 14.8, 8.2, title="Binary Labeling",
             lines=["label_ddos()", "DDoS=1 | BENIGN=0"],
             title_size=11.2, line_size=9.3, zorder=4)
    draw_arrow(ax, 11.8, 76.0, 11.8, 72.0, label="225,745 rows", label_offset=(3.8, 0))

    # Arrow 1 -> 2 (clear gap x=20.4..25.0)
    draw_arrow(ax, 20.6, 75.8, 24.8, 75.8, label="Raw DF", label_offset=(0, 2.0))

    # 2. DATA PRE-PROCESSING (x=25.0..50.2, y=62..89.5)
    draw_box(ax, 25.0, 62.0, 25.2, 27.5, title="  2. PRE-PROCESSING",
             bg="#f9fafb", header_band=True, title_size=11.5, zorder=2)
    draw_funnel_icon(ax, 26.8, 87.75, w=1.5, h=1.5)
    draw_box(ax, 26.2, 76.2, 22.8, 8.2, title="22 Canonical Features",
             lines=["Duration, Pkts/s, Bytes/s,", "Packet Len, IAT, Seg Size"],
             title_size=11.2, line_size=9.2, zorder=4)
    draw_box(ax, 26.2, 63.6, 10.6, 8.2, title="Noise Clean",
             lines=["±inf -> NaN -> 0", "float32"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_box(ax, 38.4, 63.6, 10.6, 8.2, title="Scaling",
             lines=["StandardScaler", "Fit / Load .pkl"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_arrow(ax, 31.5, 76.0, 31.5, 72.0)
    draw_arrow(ax, 37.0, 67.7, 38.2, 67.7)

    # Arrow 2 -> 3 (clear gap x=50.2..54.8)
    draw_arrow(ax, 50.4, 75.8, 54.6, 75.8, label="X, y", label_offset=(0, 2.0))

    # 3. STRATIFIED SPLIT & CLIENT PARTITIONING (x=54.8..76.4, y=62..89.5)
    draw_box(ax, 54.8, 62.0, 21.6, 27.5, title="  3. SPLIT & PARTITION",
             bg="#f9fafb", header_band=True, title_size=11.5, zorder=2)
    draw_split_icon(ax, 56.5, 87.75, w=1.5, h=1.4)
    draw_box(ax, 56.0, 76.2, 19.2, 8.2, title="Stratified Split",
             lines=["80% Train | 20% Test", "seed=42, stratify=y"],
             title_size=11.2, line_size=9.2, zorder=4)
    draw_box(ax, 56.0, 63.6, 19.2, 8.2, title="Client Partition",
             lines=["Non-IID (90%->10%)", "--clients K (100% Data)"],
             title_size=11.2, line_size=9.2, zorder=4)
    draw_arrow(ax, 65.6, 76.0, 65.6, 72.0, label="X_train", label_offset=(3.0, 0))

    # 4. MODEL INIT & MODE SELECTION (x=80.0..96.8, y=62..89.5)
    draw_box(ax, 80.0, 62.0, 16.8, 27.5, title="  4. MODEL INIT",
             bg="#f9fafb", header_band=True, title_size=11.5, zorder=2)
    draw_gear_icon(ax, 81.8, 87.75, r=0.72)
    draw_box(ax, 81.1, 76.2, 14.6, 8.2, title="DNN (4,097)",
             lines=["22->64->Drop(.2)", "->32->16->1 (Sig)"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_box(ax, 81.1, 63.6, 14.6, 8.2, title="Mode & Rnd 0",
             lines=["FineTune: 5e-5,1ep", "Scratch: 1e-3,3ep"],
             title_size=10.8, line_size=9.0, zorder=4)
    draw_arrow(ax, 88.4, 76.0, 88.4, 72.0)

    # =========================================================================
    # ROW 2 (BOTTOM: RIGHT -> LEFT SNAKE FLOW) — FEDAVG LOOP, EVAL, ARTIFACTS
    # =========================================================================

    # 5. FEDERATED AVERAGING LOOP (x=47.0..96.8, y=6.0..54.5)
    draw_box(ax, 47.0, 6.0, 49.8, 48.5, title="5. FEDERATED AVERAGING LOOP (R ROUNDS — FedAvg)",
             bg="#f9fafb", header_band=True, title_size=11.8, zorder=2)

    # Clean vertical connectors from Row 1 -> Row 2 (zero crossings)
    draw_arrow(ax, 65.6, 61.8, 65.6, 54.7, label="K Client Shards (X_k, y_k) & X_test", label_offset=(-2.0, 0.1))
    draw_arrow(ax, 88.4, 61.8, 88.4, 54.7, label="W^(0) & Baseline", label_offset=(0, 0.1))

    # 5a. Global Server Broadcast
    draw_box(ax, 49.2, 43.2, 40.8, 6.6, title="Global Server Broadcast  W^(t)",
             lines=["Distribute global weights to K clients"],
             title_size=11.5, line_size=9.4, zorder=4)

    # 5b. Local Client Nodes (Parallel Private Training)
    draw_box(ax, 49.2, 27.8, 12.2, 10.2, title="Client 1",
             lines=["~90% DDoS", "local_train()", "Adam, b=256"],
             title_size=11.2, line_size=9.0, zorder=4)
    draw_box(ax, 62.6, 27.8, 12.2, 10.2, title="Client 2",
             lines=["Skewed Shard", "local_train()", "Adam, b=256"],
             title_size=11.2, line_size=9.0, zorder=4)
    ax.text(76.3, 32.9, "• • •", ha="center", va="center", color="#111827", fontsize=16, weight="bold", zorder=5)
    draw_box(ax, 77.8, 27.8, 12.2, 10.2, title="Client K",
             lines=["~10% DDoS", "local_train()", "Adam, b=256"],
             title_size=11.2, line_size=9.0, zorder=4)

    # Broadcast -> Clients (3 strictly vertical arrows)
    draw_arrow(ax, 55.3, 43.0, 55.3, 38.2)
    draw_arrow(ax, 68.7, 43.0, 68.7, 38.2)
    draw_arrow(ax, 83.9, 43.0, 83.9, 38.2)

    # 5c. FedAvg Aggregation Bar (spans under all 3 clients -> 100% vertical client arrows!)
    draw_box(ax, 49.2, 15.8, 40.8, 7.2, title="FedAvg Server Aggregation — federated_average()",
             lines=["W^(t+1) = Sum(n_k / N * W_k)   |   Raw Data Never Shared"],
             title_size=11.2, line_size=9.3, zorder=4)

    # Clients -> FedAvg (3 strictly vertical arrows, zero diagonals!)
    draw_arrow(ax, 55.3, 27.6, 55.3, 23.2, label="W_1, n_1", label_offset=(-3.3, 0.1))
    draw_arrow(ax, 68.7, 27.6, 68.7, 23.2, label="W_2, n_2", label_offset=(-3.3, 0.1))
    draw_arrow(ax, 83.9, 27.6, 83.9, 23.2, label="W_K, n_K", label_offset=(-3.4, 0.1))

    # 5d. Round Test Eval
    draw_box(ax, 55.0, 7.2, 35.0, 6.2, title="Round Test Eval (X_test, y_test)",
             lines=["Compute Round Loss & Accuracy (1 .. R)"],
             title_size=11.0, line_size=9.2, zorder=4)

    # FedAvg -> Round Test Eval (straight down)
    draw_arrow(ax, 72.5, 15.6, 72.5, 13.6)

    # Round Loop-Back along clear right channel inside Box 5 (x=94.2)
    ax.plot([90.2, 94.2, 94.2, 90.2], [10.3, 10.3, 46.5, 46.5], color="#111827", lw=1.7, ls="--", zorder=5)
    draw_arrow(ax, 91.2, 46.5, 90.2, 46.5, lw=1.7)
    ax.text(94.2, 28.5, "Next\nRound\n(t < R)", ha="center", va="center", color="#000000",
            fontsize=9.0, weight="bold",
            bbox=dict(boxstyle="square,pad=0.2", facecolor="#f9fafb", edgecolor="none"), zorder=6)

    # =========================================================================
    # LEFT SIDE OF ROW 2: 6. FINAL EVALUATION & 7. ARTIFACT EXPORT
    # =========================================================================

    # 6. FINAL EVALUATION & COMPARISON (x=3.2..42.2, y=31.0..54.5)
    draw_box(ax, 3.2, 31.0, 39.0, 23.5, title="  6. FINAL EVALUATION",
             bg="#f9fafb", header_band=True, title_size=11.8, zorder=2)
    draw_chart_icon(ax, 5.2, 52.75, w=1.7, h=1.4)
    draw_box(ax, 4.6, 33.0, 18.2, 14.2, title="Test Metrics",
             lines=["evaluate_model()", "Acc, Prec, Rec, F1", "TP/TN/FP/FN, AUC"],
             title_size=11.0, line_size=9.2, zorder=4)
    draw_box(ax, 24.4, 33.0, 16.4, 14.2, title="Local vs Global",
             lines=["Clients 1..K vs", "Global Accuracy", "on X_test"],
             title_size=11.0, line_size=9.2, zorder=4)
    draw_arrow(ax, 23.0, 40.1, 24.2, 40.1)

    # Arrow Box 5 -> Box 6 (clear horizontal gap x=47.0 -> 42.2 at y=40.5)
    draw_arrow(ax, 46.8, 40.5, 42.4, 40.5, label="W^(R)", label_offset=(0, 1.9))

    # 7. SAVED ARTIFACTS (x=3.2..42.2, y=6.0..25.5)
    draw_box(ax, 3.2, 6.0, 39.0, 19.5, title="7. EXPORTED ARTIFACTS",
             bg="#f9fafb", header_band=True, title_size=11.8, zorder=2)
    draw_box(ax, 4.4, 7.6, 12.6, 11.4, title="Models",
             lines=["global_model.keras", "global_model.h5"],
             title_size=10.8, line_size=8.6, zorder=4)
    draw_box(ax, 17.8, 7.6, 9.6, 11.4, title="Scaler",
             lines=["scaler.pkl", "StandardScaler"],
             title_size=10.8, line_size=8.6, zorder=4)
    draw_box(ax, 28.2, 7.6, 12.8, 11.4, title="Plots",
             lines=["convergence_plot.png", "roc_curve.png"],
             title_size=10.8, line_size=8.6, zorder=4)

    # Arrow Box 6 -> Box 7 (straight down at x=22.7)
    draw_arrow(ax, 22.7, 30.8, 22.7, 25.8, label="Save Validated Outputs", label_offset=(7.2, 0))

    # Caption neatly centered below the outer frame
    ax.text(50, 2.2, "Continual Fine-Tuning: Subsequent runs auto-load docs/global_model.keras + scaler.pkl into Phase 2 & Phase 4 (unless --from-scratch is passed)",
            ha="center", va="center", color="#111827", fontsize=9.8, weight="bold")

    plt.tight_layout()
    plt.savefig(PNG_OUT, dpi=220, facecolor="#ffffff", edgecolor="none")
    plt.savefig(SVG_OUT, format="svg", facecolor="#ffffff", edgecolor="none")
    plt.close()
    print(f"[OK] Generated {PNG_OUT} and {SVG_OUT}")


if __name__ == "__main__":
    create_training_architecture()
