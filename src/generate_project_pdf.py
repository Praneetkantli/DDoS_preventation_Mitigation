"""
Generates a comprehensive, publication-grade PDF technical documentation report
for the Federated Fraud & DDoS Detection Engine.

Output:
- d:/fraud-detection-federated/Complete_Project_Documentation.pdf
"""

import os
from PIL import Image as PILImage

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, mm
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak,
    KeepTogether,
    HRFlowable,
)

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DOCS_DIR = os.path.join(ROOT_DIR, "docs")
PDF_OUT = os.path.join(ROOT_DIR, "Complete_Project_Documentation.pdf")

# Color Palette (Clean Executive / Engineering Theme)
NAVY = colors.HexColor("#0F172A")
SLATE_DARK = colors.HexColor("#1E293B")
SLATE_MID = colors.HexColor("#475569")
SLATE_LIGHT = colors.HexColor("#F1F5F9")
BORDER_GRAY = colors.HexColor("#CBD5E1")
ACCENT_BLUE = colors.HexColor("#1D4ED8")
ACCENT_BG = colors.HexColor("#EFF6FF")
WARN_BG = colors.HexColor("#FEF2F2")
WARN_BORDER = colors.HexColor("#DC2626")
CODE_BG = colors.HexColor("#F8FAFC")


def build_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="CoverTitle",
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=30,
        textColor=NAVY,
        alignment=TA_LEFT,
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="CoverSubtitle",
        fontName="Helvetica",
        fontSize=12.5,
        leading=18,
        textColor=SLATE_MID,
        alignment=TA_LEFT,
        spaceAfter=18,
    ))
    styles.add(ParagraphStyle(
        name="ChapterTitle",
        fontName="Helvetica-Bold",
        fontSize=16,
        leading=21,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=12.5,
        leading=16,
        textColor=ACCENT_BLUE,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="SubSectionTitle",
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=14,
        textColor=SLATE_DARK,
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True,
    ))
    styles.add(ParagraphStyle(
        name="Body",
        fontName="Helvetica",
        fontSize=9.8,
        leading=14.2,
        textColor=SLATE_DARK,
        alignment=TA_JUSTIFY,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        name="BulletItem",
        fontName="Helvetica",
        fontSize=9.6,
        leading=13.8,
        textColor=SLATE_DARK,
        leftIndent=14,
        firstLineIndent=-8,
        spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="CodeBlock",
        fontName="Courier",
        fontSize=8.2,
        leading=11.0,
        textColor=NAVY,
        leftIndent=6,
        rightIndent=6,
        spaceBefore=4,
        spaceAfter=6,
    ))
    styles.add(ParagraphStyle(
        name="Caption",
        fontName="Helvetica-Oblique",
        fontSize=8.6,
        leading=11.5,
        textColor=SLATE_MID,
        alignment=TA_CENTER,
        spaceBefore=4,
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="TableHeader",
        fontName="Helvetica-Bold",
        fontSize=8.8,
        leading=11.2,
        textColor=colors.white,
        alignment=TA_LEFT,
    ))
    styles.add(ParagraphStyle(
        name="TableCell",
        fontName="Helvetica",
        fontSize=8.4,
        leading=11.2,
        textColor=SLATE_DARK,
        alignment=TA_LEFT,
    ))
    styles.add(ParagraphStyle(
        name="CalloutText",
        fontName="Helvetica",
        fontSize=9.2,
        leading=13.2,
        textColor=NAVY,
        alignment=TA_LEFT,
    ))
    return styles


def make_table(data, col_widths, styles, zebra=True):
    """Creates a clean wrapped table with Paragraph cells so text never overflows."""
    formatted = []
    for r_idx, row in enumerate(data):
        style_to_use = styles["TableHeader"] if r_idx == 0 else styles["TableCell"]
        formatted.append([Paragraph(str(cell), style_to_use) for cell in row])

    tbl = Table(formatted, colWidths=col_widths, repeatRows=1)
    ts = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ]
    if zebra:
        for i in range(1, len(formatted)):
            if i % 2 == 0:
                ts.append(("BACKGROUND", (0, i), (-1, i), SLATE_LIGHT))
    tbl.setStyle(TableStyle(ts))
    return tbl


def make_callout(text, styles, bg=ACCENT_BG, border=ACCENT_BLUE):
    tbl = Table([[Paragraph(text, styles["CalloutText"])]], colWidths=[480])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, border),
        ("BOX", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
    ]))
    return tbl


def make_code_box(code_text, styles):
    escaped = (
        code_text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br/>")
        .replace(" ", "&nbsp;")
    )
    tbl = Table([[Paragraph(escaped, styles["CodeBlock"])]], colWidths=[480])
    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
        ("BOX", (0, 0), (-1, -1), 0.6, BORDER_GRAY),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
    ]))
    return tbl


def embed_image(img_path, max_width=480, max_height=340):
    """Loads image and scales proportionally to fit within max_width x max_height."""
    if not os.path.exists(img_path):
        return None
    with PILImage.open(img_path) as im:
        iw, ih = im.size
    aspect = ih / float(iw)
    w = max_width
    h = w * aspect
    if h > max_height:
        h = max_height
        w = h / aspect
    return Image(img_path, width=w, height=h)


def header_footer(canvas, doc):
    canvas.saveState()
    page_num = canvas.getPageNumber()
    if page_num > 1:
        canvas.setStrokeColor(BORDER_GRAY)
        canvas.setLineWidth(0.5)
        canvas.line(40, A4[1] - 36, A4[0] - 40, A4[1] - 36)
        canvas.setFont("Helvetica-Bold", 8)
        canvas.setFillColor(SLATE_MID)
        canvas.drawString(40, A4[1] - 28, "Federated Fraud & DDoS Detection Engine — Technical Documentation")
        canvas.drawRightString(A4[0] - 40, A4[1] - 28, "Architecture, Implementation & Operations")

        canvas.line(40, 34, A4[0] - 40, 34)
        canvas.setFont("Helvetica", 8)
        canvas.drawString(40, 22, "CICIDS2017 | TensorFlow FedAvg | FLEAM Policy Engine | FastAPI")
        canvas.drawRightString(A4[0] - 40, 22, f"Page {page_num}")
    canvas.restoreState()


def bullet(text, styles):
    return Paragraph(f"•  {text}", styles["BulletItem"])


def build_pdf():
    styles = build_styles()
    doc = SimpleDocTemplate(
        PDF_OUT,
        pagesize=A4,
        leftMargin=42,
        rightMargin=42,
        topMargin=48,
        bottomMargin=46,
        title="Federated Fraud & DDoS Detection Engine - Complete Technical Documentation",
        author="Project Engineering Documentation",
    )

    story = []

    # =========================================================================
    # COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 6))
    story.append(Paragraph("TECHNICAL REFERENCE & SYSTEM ARCHITECTURE", ParagraphStyle(
        "Tag", fontName="Helvetica-Bold", fontSize=10, textColor=ACCENT_BLUE, spaceAfter=5
    )))
    story.append(Paragraph("Federated Fraud &amp; DDoS Detection Engine", styles["CoverTitle"]))
    story.append(Paragraph(
        "Complete End-to-End Documentation: Privacy-Preserving Non-IID Federated Learning (FedAvg), "
        "Continual Fine-Tuning, Real-Time Scapy/Npcap Packet Inspection, 22-Feature Behavioral Profiling, "
        "FLEAM Attacker-Centric Policy Engine, Operating System Firewall Quarantine, and FastAPI Web Dashboard.",
        styles["CoverSubtitle"]
    ))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAVY, spaceAfter=10))

    cover_meta = [
        ["Subsystem", "Core Technology / Algorithm", "Key Files"],
        ["Federated Training & Fine-Tuning", "TensorFlow / Keras DNN (4,097 params), FedAvg, Dynamic Non-IID Split", "src/ddos_main.py, src/ddos_detector.py"],
        ["Feature Engineering", "22 Canonical CICIDS2017 Bidirectional Flow Features, StandardScaler", "src/feature_extractor.py, webapp/app.py"],
        ["Read-Only Inference", "Batch CSV & Live Watch Mode (compile=False, No Weight Drift)", "src/live_predict.py, webapp/app.py"],
        ["Policy & Mitigation (FLEAM)", "60s Sliding Window Tracker, 22-Feature Profiler, OS Firewall Drop", "src/policy_engine.py"],
        ["Web Service & Live UI", "FastAPI REST API, Server-Sent Events (SSE), Interactive HTML HUD", "webapp/app.py, webapp/static/index.html"],
        ["Validation & Simulation", "UDP Ephemeral Flood Generator, Automated API Test Suite", "src/simulate_ddos.py, webapp/test_verifier.py"],
    ]
    story.append(make_table(cover_meta, [130, 215, 135], styles))
    story.append(Spacer(1, 10))

    story.append(make_callout(
        "<b>Executive Highlight:</b> On the CICIDS2017 DDoS benchmark (225,745 flows; 5 Non-IID edge clients; 10 FedAvg rounds), "
        "the aggregated Global Model achieves <b>99.88% Accuracy</b>, <b>99.90% Precision</b>, <b>99.89% Recall</b>, "
        "<b>99.89% F1-Score</b>, and <b>0.9999 ROC-AUC</b>—outperforming local biased clients while keeping raw traffic completely private. "
        "During live operation, inference remains strictly read-only while the FLEAM Policy Engine tracks repeat offenders and "
        "enforces native Windows (<i>netsh advfirewall</i>) and Linux (<i>iptables</i>) drops.",
        styles
    ))
    story.append(Spacer(1, 8))

    # Table of Contents Summary
    story.append(Paragraph("Document Contents", styles["SectionTitle"]))
    toc_rows = [
        ["Chapter", "Topic Covered"],
        ["Chapter 1", "Problem Formulation, Privacy Motivation & Research Alignment (FLEAM & MiTFed)"],
        ["Chapter 2", "End-to-End Combined System Architecture & Repository Inventory"],
        ["Chapter 3", "CICIDS2017 Dataset, Data Hygiene & 22 Canonical Flow Features"],
        ["Chapter 4", "Dynamic Federated Learning, Non-IID Splitting, Continual Fine-Tuning & Results"],
        ["Chapter 5", "Live Packet Capture, Flow Extraction & Strictly Read-Only Inference"],
        ["Chapter 6", "FLEAM Policy Engine, 22-Feature Behavioral Profiling & OS Firewall Blocking"],
        ["Chapter 7", "FastAPI Backend, REST/SSE APIs & Interactive Web Dashboard"],
        ["Chapter 8", "Execution Guide, DDoS Simulation, Verification & Troubleshooting"],
    ]
    story.append(make_table(toc_rows, [85, 395], styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 1: PROBLEM FORMULATION & RESEARCH ALIGNMENT
    # =========================================================================
    story.append(Paragraph("1. Problem Formulation, Motivation &amp; Research Alignment", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph("1.1 Why Centralized Intrusion Detection Fails", styles["SectionTitle"]))
    story.append(Paragraph(
        "Conventional Distributed Denial of Service (DDoS) and financial fraud detection systems aggregate all raw telemetry—network "
        "packet captures, IP addresses, session timestamps, and transaction logs—into a centralized Security Operations Center (SOC) "
        "or data lake. This centralized paradigm suffers from three critical engineering and regulatory flaws:",
        styles["Body"]
    ))
    story.append(bullet("<b>Data Privacy &amp; Compliance Violations:</b> Regulations such as GDPR, PCI-DSS, and FFIEC strictly prohibit transferring unredacted customer or network telemetry across organizational boundaries.", styles))
    story.append(bullet("<b>Bandwidth Saturation &amp; Latency:</b> Streaming gigabytes of raw PCAP traffic across WAN links delays threat detection during high-volume volumetric attacks.", styles))
    story.append(bullet("<b>Single Point of Failure:</b> A centralized data repository becomes an attractive target for data exfiltration and volumetric exhaustion.", styles))

    story.append(Paragraph("1.2 Federated Learning + Attacker-Centric Mitigation", styles["SectionTitle"]))
    story.append(Paragraph(
        "This project solves these challenges through a <b>two-phase architecture</b>. In Phase 1, distributed edge nodes train local "
        "Deep Neural Networks (DNNs) on private Non-IID traffic shards and exchange only model weight tensors with an aggregation server "
        "via <b>Federated Averaging (FedAvg)</b>—raw flow data never leaves any client. In Phase 2, the trained global model executes "
        "strictly read-only inference on live packets or uploaded CSV files, feeding detections into a <b>FLEAM-inspired Policy Engine</b> "
        "that identifies repeat offending devices, profiles their behavioral attack class, and enforces OS-level firewall blocks.",
        styles["Body"]
    ))

    story.append(Paragraph("1.3 Alignment with Academic Research (FLEAM &amp; MiTFed)", styles["SectionTitle"]))
    research_tbl = [
        ["Framework", "Core Concept Adopted", "Implementation in This Project"],
        ["FLEAM (IEEE IIoT)", "Attacker-centric defense near the source via Monitor & Policing Module (MPM) and DDoS Policy Module (DPM).", "src/policy_engine.py tracks repeat offenses per Source IP over a 60s sliding window and triggers quarantine at >= 3 attacks."],
        ["MiTFed (2023)", "Collaborative federated training across isolated domains + automated SDN/network rule enforcement.", "Non-IID FedAvg training across K clients (ddos_detector.py) + automated netsh/iptables drop rule generation and execution."],
    ]
    story.append(make_table(research_tbl, [105, 185, 190], styles))
    story.append(Spacer(1, 10))

    # =========================================================================
    # CHAPTER 2: COMPLETE SYSTEM ARCHITECTURE & REPOSITORY INVENTORY
    # =========================================================================
    story.append(Paragraph("2. Complete System Architecture &amp; Repository Inventory", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph(
        "The complete system cleanly separates <b>Model Training (Phase 1)</b> from <b>Live/Batch Inference &amp; Mitigation (Phase 2)</b>. "
        "Artifacts produced by Phase 1 (<i>docs/global_model.keras</i>, <i>docs/global_model.h5</i>, and <i>scaler.pkl</i>) are loaded "
        "strictly read-only by Phase 2 so incoming untrusted traffic can never corrupt or poison the learned decision boundary.",
        styles["Body"]
    ))

    comb_img = embed_image(os.path.join(DOCS_DIR, "combined_architecture_diagram.png"), max_width=495, max_height=375)
    if comb_img:
        story.append(comb_img)
        story.append(Paragraph("Figure 2.1: Complete End-to-End Architecture combining Federated Training (Modules 1–7) and Live/CSV Mitigation (Modules 8–14).", styles["Caption"]))

    story.append(Paragraph("2.1 Core Production Files &amp; Responsibilities", styles["SectionTitle"]))
    inv_rows = [
        ["File Path", "Size", "Primary Responsibility"],
        ["src/ddos_main.py", "1.3 KB", "CLI entry point for federated training (--data, --clients, --rounds, --test-size, --from-scratch)."],
        ["src/ddos_detector.py", "16.1 KB", "Core FedAvg engine: CSV loading, 22-feature preprocessing, dynamic K-client Non-IID split, DNN, fine-tuning, dual export, evaluation & plots."],
        ["src/policy_engine.py", "15.8 KB", "FLEAM Policy Engine: 60s sliding-window IP tracker, 22-feature behavioral profiler, auto-quarantine, Windows netsh / Linux iptables firewall execution."],
        ["src/feature_extractor.py", "18.6 KB", "Standalone PCAP-to-CSV flow feature extractor computing all 22 CICIDS2017 metrics plus network metadata."],
        ["src/live_predict.py", "22.0 KB", "Standalone strictly read-only CLI inference tool (batch and --watch mode) integrated with FLEAM repeat-offender alerts."],
        ["src/capture_live.py", "16.9 KB", "CLI live packet sniffer with interface scoring and streaming PCAP writer."],
        ["src/simulate_ddos.py", "5.9 KB", "Synthetic UDP flood generator sending multi-packet ephemeral bursts for testing Wi-Fi or Loopback detection."],
        ["webapp/app.py", "28.0 KB", "FastAPI server managing background Scapy sniffing, ingress quarantine drop filtering, CSV batch prediction, firewall APIs, and SSE streaming."],
        ["webapp/static/index.html", "~35 KB", "Single-page responsive dashboard with CSV Batch Predictor, FLEAM Offender Table, Live Stream HUD, and Quarantine Controls."],
        ["webapp/test_verifier.py", "4.5 KB", "Automated verification harness for health check, CSV prediction, validation errors, and capture APIs."],
    ]
    story.append(make_table(inv_rows, [130, 45, 305], styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 3: DATASET, DATA HYGIENE & 22 CANONICAL FEATURES
    # =========================================================================
    story.append(Paragraph("3. CICIDS2017 Dataset, Hygiene &amp; 22 Flow Features", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph("3.1 Benchmark Dataset Overview", styles["SectionTitle"]))
    story.append(Paragraph(
        "Training uses the UNB CICIDS2017 DDoS benchmark dataset located at <i>data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv</i>. "
        "Raw records contain <b>225,745 network flows</b> across <b>85 columns</b>. Upon ingestion via <i>load_cicids2017()</i> and "
        "<i>label_ddos()</i>, column names and string labels are stripped of leading/trailing whitespace, non-matching labels are filtered out, "
        "and binary ground-truth targets are assigned:",
        styles["Body"]
    ))
    story.append(bullet("<b>DDoS Class (Label = 1):</b> 128,027 flows (<b>56.7%</b> of dataset).", styles))
    story.append(bullet("<b>BENIGN Class (Label = 0):</b> 97,718 flows (<b>43.3%</b> of dataset).", styles))
    story.append(bullet("<b>Stratified Train/Test Split:</b> 80% Training (<b>180,596 flows</b>) and 20% Hold-out Test (<b>45,149 flows</b>) with <i>random_state=42</i> and <i>stratify=y</i>.", styles))

    story.append(Paragraph("3.2 The 22 Canonical Flow Features", styles["SectionTitle"]))
    story.append(Paragraph(
        "Out of the 85 raw CICIDS2017 columns, exactly <b>22 numeric flow-level features</b> (defined in <i>FEATURES</i> inside "
        "<i>src/ddos_detector.py</i> and matched identically in <i>src/feature_extractor.py</i> and <i>webapp/app.py</i>) are extracted. "
        "These features capture timing, volume, packet geometry, and inter-arrival dynamics without relying on volatile IP headers:",
        styles["Body"]
    ))

    feat_rows = [
        ["#", "Feature Name", "Category", "Physical Meaning & DDoS Signal"],
        ["1", "Flow Duration", "Timing", "Total duration of the bidirectional flow in microseconds."],
        ["2–3", "Total Fwd Packets / Total Backward Packets", "Counts", "Packet counts in forward vs. reverse directions (floods show high Fwd/Bwd asymmetry)."],
        ["4–5", "Total Length of Fwd / Bwd Packets", "Volume", "Cumulative payload bytes transferred in each direction."],
        ["6–8", "Fwd Packet Length Max / Min / Mean", "Geometry", "Forward packet size distribution (SYN/UDP floods cluster tightly near small sizes)."],
        ["9–11", "Bwd Packet Length Max / Min / Mean", "Geometry", "Backward packet size statistics (often 0 during unacknowledged floods)."],
        ["12–13", "Flow Bytes/s & Flow Packets/s", "Velocity", "Throughput and packet rate; volumetric bots spike Flow Packets/s dramatically."],
        ["14–15", "Flow IAT Mean & Flow IAT Std", "Inter-Arrival", "Mean and standard deviation of Inter-Arrival Time (us) across all packets."],
        ["16–17", "Fwd IAT Total & Bwd IAT Total", "Inter-Arrival", "Cumulative inter-arrival times in forward and backward directions."],
        ["18–20", "Packet Length Mean / Std / Avg Size", "Geometry", "Global packet size statistics across the entire flow."],
        ["21–22", "Avg Fwd Segment Size / Avg Bwd Segment Size", "Segment", "Mean payload segment size per direction (matches CICFlowMeter definition)."],
    ]
    story.append(make_table(feat_rows, [42, 165, 68, 205], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("3.3 Data Hygiene, StandardScaler &amp; Feature Exclusion Rationale", styles["SectionTitle"]))
    story.append(bullet("<b>Infinite &amp; NaN Sanitization:</b> High-rate division by near-zero flow durations in CICIDS2017 produces <i>+inf</i> and <i>-inf</i> values in rate columns. <i>preprocess()</i> replaces all <i>[+inf, -inf]</i> with <i>NaN</i>, fills <i>NaN</i> with <i>0</i>, and casts to <i>np.float32</i>.", styles))
    story.append(bullet("<b>StandardScaler Alignment:</b> Features are standardized to zero mean and unit variance using <i>sklearn.preprocessing.StandardScaler</i>. On fresh training, the scaler is fitted on the training data and serialized to <i>scaler.pkl</i>. During continual fine-tuning or live inference, <i>scaler.pkl</i> is loaded strictly with <i>transform()</i> so feature distributions remain mathematically aligned with existing model weights.", styles))
    story.append(bullet("<b>Why IP/MAC Addresses Are Excluded from ML Training:</b> Training a neural network directly on IP or MAC addresses causes <i>IP memorization</i> (failing to generalize to new attacker IPs), introduces invalid ordinal math on 32-bit identifiers, breaks Federated Learning privacy guarantees, and is trivially bypassed by IP spoofing. Instead, the neural network learns pure traffic physics from the 22 features while <i>Src IP</i> metadata is passed alongside to the FLEAM Policy Engine.", styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 4: FEDERATED LEARNING & CONTINUAL FINE-TUNING
    # =========================================================================
    story.append(Paragraph("4. Federated Learning, Non-IID Splitting &amp; Continual Fine-Tuning", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    train_img = embed_image(os.path.join(DOCS_DIR, "training_architecture_diagram.png"), max_width=495, max_height=295)
    if train_img:
        story.append(train_img)
        story.append(Paragraph("Figure 4.1: Detailed Federated Training Pipeline Architecture (src/ddos_main.py and src/ddos_detector.py).", styles["Caption"]))

    story.append(Paragraph("4.1 Dynamic K-Client Non-IID Partitioning (100% Data Utilization)", styles["SectionTitle"]))
    story.append(Paragraph(
        "Real-world edge networks never experience identical attack rates: one gateway may face a heavy DDoS botnet while another sees mostly "
        "legitimate user traffic. <i>split_clients_non_iid(X, y, num_clients)</i> dynamically supports any client count <b>K</b> passed via "
        "<i>--clients K</i> while utilizing <b>100% of all 180,596 training samples</b>:",
        styles["Body"]
    ))
    story.append(bullet("Target DDoS skew ratios are generated linearly from <b>0.90 to 0.10</b> via <i>np.linspace(0.9, 0.1, K)</i> (or <i>[0.5]</i> if <i>K=1</i>).", styles))
    story.append(bullet("DDoS and BENIGN index pools are shuffled (<i>seed=42</i>) and allocated proportionally using normalized weights <i>ratios / sum(ratios)</i> and <i>(1 - ratios) / sum(1 - ratios)</i>, assigning any integer remainder to the final client.", styles))
    story.append(bullet("Because the dataset itself is 56.7% DDoS / 43.3% BENIGN, consuming 100% of samples across roughly equal client sizes yields observed 5-client splits of: <b>Client 1</b>: 39,997 (92.2% DDoS), <b>Client 2</b>: 38,058 (75.4%), <b>Client 3</b>: 36,118 (56.7%), <b>Client 4</b>: 34,178 (36.0%), <b>Client 5</b>: 32,245 (12.7%) — summing exactly to <b>180,596 samples</b>.", styles))

    story.append(Paragraph("4.2 Deep Neural Network &amp; FedAvg Aggregation", styles["SectionTitle"]))
    story.append(Paragraph(
        "<i>build_model(input_dim, lr)</i> constructs a lightweight 4-layer Sequential Dense DNN totaling <b>4,097 trainable parameters</b> "
        "(compact enough for millisecond CPU inference and fast federated weight synchronization):",
        styles["Body"]
    ))
    story.append(make_code_box(
        "Input(22) -> Dense(64, ReLU) -> Dropout(0.20) -> Dense(32, ReLU)\n"
        "         -> Dense(16, ReLU) -> Dense(1, Sigmoid)\n"
        "Optimizer: Adam(learning_rate=lr) | Loss: binary_crossentropy | Batch: 256",
        styles
    ))
    story.append(Paragraph(
        "In each communication round <i>t = 1..R</i>, the server broadcasts global weights <i>W^(t)</i> (summarized in console via "
        "<i>summarize_weights()</i> showing total L2 norm and per-layer means). Each client trains locally with <i>local_train()</i> and uploads "
        "<i>(W_k, n_k)</i> plus local loss and accuracy. The server computes the sample-weighted average via <i>federated_average()</i>: "
        "<b>W^(t+1) = Sum_k (n_k / N) * W_k</b>, then evaluates the aggregated global model on the unseen hold-out test set.",
        styles["Body"]
    ))

    story.append(Paragraph("4.3 Continual Fine-Tuning vs. Training From Scratch", styles["SectionTitle"]))
    ft_tbl = [
        ["Parameter", "Fine-Tuning Mode (Default when model exists)", "From-Scratch Mode (--from-scratch)"],
        ["Initialization", "Auto-loads docs/global_model.keras (or .h5)", "Fresh randomized Keras weights"],
        ["Scaler Handling", "Loads scaler.pkl (fit_scaler=False)", "Fits new StandardScaler & overwrites scaler.pkl"],
        ["Learning Rate (lr)", "0.00005 (gentle update, prevents forgetting)", "0.001 (standard Adam convergence)"],
        ["Local Epochs / Round", "1 epoch (prevents Non-IID client drift)", "3 epochs (rapid initial feature learning)"],
        ["Baseline Check", "Evaluates Round 0 before Round 1 begins", "Evaluates Round 0 before Round 1 begins"],
    ]
    story.append(make_table(ft_tbl, [105, 195, 180], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("4.4 Dual Model Persistence &amp; Empirical Evaluation", styles["SectionTitle"]))
    story.append(Paragraph(
        "Upon completion, <i>run_ddos_detection()</i> saves the final model in both native Keras format (<i>docs/global_model.keras</i>) "
        "and legacy HDF5 format (<i>docs/global_model.h5</i>) for complete backwards compatibility. On the 5-client, 10-round CICIDS2017 "
        "DDoS benchmark (45,149 test flows), the Global Model achieved: <b>Loss: 0.0052</b>, <b>Accuracy: 99.88%</b>, "
        "<b>Precision: 99.90%</b>, <b>Recall: 99.89%</b>, <b>F1-Score: 99.89%</b>, and <b>AUC: 0.9999</b> "
        "(TP: 25,576, TN: 19,519, FP: 25, FN: 29), outperforming skewed local clients such as Client 5 (99.63%).",
        styles["Body"]
    ))

    conv_img = embed_image(os.path.join(DOCS_DIR, "convergence_plot.png"), max_width=295, max_height=155)
    roc_img = embed_image(os.path.join(DOCS_DIR, "roc_curve.png"), max_width=175, max_height=155)
    if conv_img and roc_img:
        plot_tbl = Table([[conv_img, roc_img]], colWidths=[305, 185])
        plot_tbl.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
        story.append(plot_tbl)
        story.append(Paragraph(
            "Figure 4.2: Saved Convergence Plot (docs/convergence_plot.png) and ROC Curve (docs/roc_curve.png) currently on disk from the Nov 24 fine-tuning run (AUC = 0.8633).",
            styles["Caption"]
        ))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 5: LIVE PACKET CAPTURE, EXTRACTION & READ-ONLY INFERENCE
    # =========================================================================
    story.append(Paragraph("5. Live Packet Capture, Flow Extraction &amp; Read-Only Inference", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    live_img = embed_image(os.path.join(DOCS_DIR, "live_architecture_diagram.png"), max_width=495, max_height=295)
    if live_img:
        story.append(live_img)
        story.append(Paragraph("Figure 5.1: Detailed Live Detection, Batch CSV Prediction, FLEAM Policy &amp; OS Firewall Architecture.", styles["Caption"]))

    story.append(Paragraph("5.1 Real-Time Packet Sniffing &amp; Flow Reconstruction", styles["SectionTitle"]))
    story.append(Paragraph(
        "The live pipeline (inside <i>LivePipelineManager._run_loop()</i> in <i>webapp/app.py</i>, as well as CLI tools <i>src/capture_live.py</i> "
        "and <i>src/feature_extractor.py</i>) captures packets in micro-batches using <b>Scapy + Npcap</b> (<i>count=35, timeout=1.2s</i>). "
        "Users can choose the default physical/Wi-Fi adapter or resolve the local <b>Loopback</b> adapter (<i>127.0.0.1</i>) via "
        "<i>resolve_iface_name()</i>. Note that raw packet sniffing on Windows requires an Administrator terminal and Npcap installed.",
        styles["Body"]
    ))
    story.append(bullet("<b>Bidirectional Flow Key:</b> Packets are grouped into conversations using the canonical tuple <i>(sorted([(src_ip, src_port), (dst_ip, dst_port)]), proto)</i>. Flows with fewer than 2 packets are discarded.", styles))
    story.append(bullet("<b>Timing &amp; MTU Clamping:</b> Flow durations are converted to microseconds, rate durations are floored at <i>0.10s</i> to avoid infinite spikes on sub-millisecond bursts, and packet sizes are clamped to Ethernet MTU (1,500 bytes).", styles))
    story.append(bullet("<b>Metadata Preservation:</b> Alongside the 22 numerical features, the extractor retains <i>Timestamp</i>, <i>Src IP</i>, <i>Dst IP</i>, <i>Src Port</i>, <i>Dst Port</i>, <i>Protocol</i>, <i>Protocol_Name</i>, and <i>Total Packets</i> for dashboard display and FLEAM device tracking.", styles))

    story.append(Paragraph("5.2 Strictly Read-Only Inference Guarantee", styles["SectionTitle"]))
    story.append(Paragraph(
        "Both <i>src/live_predict.py</i> (<i>load_model(..., compile=False)</i>) and <i>webapp/app.py</i> (<i>predict_flows()</i> &amp; "
        "<i>/api/predict-csv</i>) execute inference strictly read-only. <b>Neither the neural network weights nor <i>scaler.pkl</i> are ever "
        "updated during live capture or CSV upload.</b> This guarantees three security properties:",
        styles["Body"]
    ))
    story.append(bullet("<b>Zero Concept Drift:</b> Because incoming traffic lacks verified ground-truth labels, self-training on predictions would amplify errors.", styles))
    story.append(bullet("<b>Poisoning Resistance:</b> Attackers cannot craft deceptive flows to retrain and blind the deployed detector.", styles))
    story.append(bullet("<b>Low Latency:</b> Forward-only batched <i>model.predict()</i> executes in milliseconds under <i>INFERENCE_LOCK</i>. Thresholds are configurable: <b>0.80</b> default for live browsing (minimizing false alarms) and <b>0.50</b> for CICIDS/CSV evaluation.", styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 6: FLEAM POLICY ENGINE, PROFILING & OS FIREWALL
    # =========================================================================
    story.append(Paragraph("6. FLEAM Policy Engine, Behavioral Profiling &amp; OS Firewall", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph("6.1 Repeat Offender Tracking (src/policy_engine.py)", styles["SectionTitle"]))
    story.append(Paragraph(
        "A single flagged flow could be transient noise, whereas repeated malicious flows from the same device confirm an active attack. "
        "<i>FLEAMPolicyEngine</i> tracks DDoS incidents per cleaned <i>Source IP</i> across two modes:",
        styles["Body"]
    ))
    story.append(bullet("<b>Live Sliding Window (record_flow):</b> Maintains incident timestamps per IP within a <b>60-second window</b> (discarding expired entries). Escalates status: <b>LOW</b> (1 incident) &rarr; <b>SUSPICIOUS</b> (2 incidents) &rarr; <b>CRITICAL (Repeat Attacker)</b> (&ge; 3 incidents). Triggers auto-quarantine and respects a <b>15-second alert cooldown</b> with Windows console audio beep (1200 Hz, 300 ms).", styles))
    story.append(bullet("<b>Batch CSV Analysis (analyze_batch_dataframe):</b> Scans uploaded CSVs for identifier columns (<i>Src IP, Source IP, src_ip, ip.src, Source, srcip, source_ip</i>), ranks offending IPs by attack volume and average confidence, and generates mitigation rules. If a CSV contains only the 22 features without IP headers (e.g., <i>test/sample1.csv</i>), it automatically clusters DDoS rows into behavioral threat categories.", styles))

    story.append(Paragraph("6.2 22-Feature Behavioral Threat Profiling (categorize_from_features)", styles["SectionTitle"]))
    story.append(Paragraph(
        "To provide explainable security intelligence beyond a raw binary score, <i>categorize_from_features()</i> inspects the flow's "
        "22 feature values to classify the nature of the dangerous device:",
        styles["Body"]
    ))
    prof_tbl = [
        ["Behavioral Category", "Triggering Feature Conditions", "Attack Signature / Meaning"],
        ["Volumetric Flooder", "Flow Packets/s > 1,000 OR (Mean Length <= 80 B and Pkts/s > 100)", "Automated botnet (e.g., Mirai / UDP flood) blasting tiny high-rate packets."],
        ["Heavy Payload Saturator", "Flow Bytes/s > 500,000 OR Packet Length Mean >= 800 B", "Bandwidth exhaustion sending near-MTU oversized payloads."],
        ["Low & Slow Attacker", "Flow Duration > 10,000,000 us (10s) AND (Pkts/s < 50 OR IAT Mean > 500,000 us)", "Stealth connection-pool exhaustion (e.g., Slowloris) holding sockets open."],
        ["Asymmetric One-Way Blaster", "Total Fwd Packets > 4 AND Total Backward Packets == 0", "Unacknowledged one-way packet spraying / spoofed reflection traffic."],
        ["High-Frequency Flooder", "Fallback for confirmed DDoS flows not matching above extremes", "Distributed moderate-rate malicious attack node."],
    ]
    story.append(make_table(prof_tbl, [125, 185, 170], styles))
    story.append(Spacer(1, 8))

    story.append(Paragraph("6.3 Real OS Firewall Quarantine &amp; Ingress Flow Filtering", styles["SectionTitle"]))
    story.append(Paragraph(
        "When a device reaches the <b>CRITICAL (&ge; 3 attacks)</b> threshold—or when an operator clicks <b>Block IP</b> in the dashboard—"
        "<i>block_ip()</i> invokes <i>apply_os_firewall_rule(ip, action='block')</i>:",
        styles["Body"]
    ))
    story.append(make_code_box(
        'Windows (Admin): netsh advfirewall firewall add rule name="FED_DDOS_BLOCK_<IP>"\n'
        '                 dir=in action=block remoteip=<IP>\n'
        'Linux (Root):    iptables -A INPUT -s <IP> -j DROP\n'
        'Unblock:         netsh advfirewall firewall delete rule ... | iptables -D INPUT',
        styles
    ))
    story.append(bullet("<b>Loopback Safety Guard:</b> Addresses <i>127.0.0.1</i>, <i>localhost</i>, <i>::1</i>, and <i>0.0.0.0</i> are explicitly skipped by the OS firewall executor so local testing never locks out the FastAPI dashboard.", styles))
    story.append(bullet("<b>Ingress Quarantine Filtering (webapp/app.py):</b> Because Scapy/Npcap sniffs at Layer 2 promiscuously before the OS kernel drops packets, <i>webapp/app.py</i> filters out any flow whose <i>Src IP</i> is already in <i>policy_engine.is_ip_blocked()</i> before appending to <i>live_dataset_predicted.csv</i>, <i>predictions.csv</i>, or broadcasting to the UI table.", styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 7: FASTAPI WEB APPLICATION & INTERACTIVE DASHBOARD
    # =========================================================================
    story.append(Paragraph("7. FastAPI Web Application, REST/SSE APIs &amp; Dashboard", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph(
        "<i>webapp/app.py</i> runs on <b>Uvicorn (127.0.0.1:8000)</b>, loading the global model and scaler once during FastAPI lifespan startup "
        "and serving the single-page UI at <i>webapp/static/index.html</i>. Large CSV uploads are processed in 50,000-row chunks under "
        "<i>INFERENCE_LOCK</i>, while live flows stream to connected browsers via Server-Sent Events (SSE) with 2.0-second heartbeats.",
        styles["Body"]
    ))

    api_tbl = [
        ["Method & Endpoint", "Purpose & Payload", "Response / Behavior"],
        ["GET /", "Serves frontend UI", "Returns webapp/static/index.html."],
        ["GET /api/health", "System readiness probe", "Reports model_loaded, scaler_loaded, live_capture_active, threshold, last_capture_error."],
        ["POST /api/predict-csv", "Batch CSV upload (multipart file)", "Validates 22 features, predicts in 50K chunks, runs FLEAM batch offender analysis, returns summary + first 500 rows + repeat_attackers."],
        ["POST /api/live/start", "Start background sniffing ({iface, threshold})", "Verifies Npcap/Admin permissions, starts LivePipelineManager thread."],
        ["POST /api/live/stop", "Stop background sniffing", "Signals stop_event and closes PCAP writer cleanly."],
        ["POST /api/live/restart|reset", "Reset counters & queues", "Stops sniffer, clears flow_queue, recent_flows, and HUD counters."],
        ["GET /api/live/stream", "Real-time SSE event stream", "Pushes classified flow events, counters, and repeat_alert banners to browser."],
        ["GET /api/blocked-devices", "Fetch quarantined devices", "Returns policy_engine.get_blocked_list() with IP, reason, rule, firewall_status."],
        ["POST /api/block-device", "Manual quarantine ({ip, enforce_firewall})", "Calls block_ip() + applies Windows/Linux OS firewall rule."],
        ["POST /api/unblock-device", "Release quarantine ({ip, enforce_firewall})", "Calls unblock_ip() + deletes OS firewall rule and clears IP history."],
    ]
    story.append(make_table(api_tbl, [125, 165, 190], styles))
    story.append(Spacer(1, 10))

    story.append(Paragraph("7.1 Interactive Dashboard Capabilities (index.html)", styles["SectionTitle"]))
    story.append(bullet("<b>Tab 1 — CSV Batch Predictor:</b> Drag-and-drop CSV upload, Total/DDoS/Benign/Avg Probability HUD cards, DDoS share progress bar, <b>FLEAM Attacker-Centric Device Analysis Table</b> (showing Rank, Source IP, Behavioral Category, Incident Count, Threat Status, Feature Signature &amp; Mitigation Rule), and 500-row prediction preview.", styles))
    story.append(bullet("<b>Tab 2 — Live Stream Detection:</b> Interface selector (Default Wi-Fi vs. Loopback), Threshold selector (0.80 / 0.90 / 0.50), Start/Stop/Restart controls, live counters (including Blocked Devices), <b>Active Quarantined &amp; Blocked Attacking Devices Table</b> with one-click <i>Unblock</i>, recent 200-flow table with per-row <i>Block IP</i> buttons, and timed red alert banners on repeat attacks.", styles))
    story.append(PageBreak())

    # =========================================================================
    # CHAPTER 8: EXECUTION GUIDE, SIMULATION & VERIFICATION
    # =========================================================================
    story.append(Paragraph("8. Execution Guide, DDoS Simulation &amp; Verification", styles["ChapterTitle"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=BORDER_GRAY, spaceAfter=8))

    story.append(Paragraph("8.1 Installation &amp; Prerequisites", styles["SectionTitle"]))
    story.append(make_code_box(
        "pip install -r requirements.txt\n"
        "pip install -r requirements-web.txt\n"
        "# Windows Live Capture & Firewall Enforcement: Install Npcap (WinPcap API-compatible mode)\n"
        "# and launch PowerShell as Administrator.",
        styles
    ))

    story.append(Paragraph("8.2 Running Federated Training &amp; Fine-Tuning", styles["SectionTitle"]))
    story.append(make_code_box(
        "# Default mode: Fine-tunes existing global_model.keras/.h5 (or trains fresh)\n"
        'python src/ddos_main.py --clients 5 --rounds 10 \\\n'
        '  --data "data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"\n\n'
        "# Reset weights and train completely from scratch (re-fits scaler.pkl)\n"
        'python src/ddos_main.py --from-scratch --clients 5 --rounds 10 \\\n'
        '  --data "data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"',
        styles
    ))

    story.append(Paragraph("8.3 Running the Web Dashboard &amp; Live DDoS Simulation", styles["SectionTitle"]))
    story.append(make_code_box(
        "# Terminal 1 (Administrator PowerShell): Start FastAPI Dashboard at 127.0.0.1:8000\n"
        "python webapp/app.py\n\n"
        "# Terminal 2 (Option A - Wi-Fi / Physical Interface): Broadcast UDP burst\n"
        "python src/simulate_ddos.py --target 255.255.255.255 --continuous --interval 1\n\n"
        "# Terminal 2 (Option B - Loopback Interface): Local 127.0.0.1 UDP burst\n"
        "python src/simulate_ddos.py --continuous --interval 1",
        styles
    ))

    story.append(Paragraph("8.4 Standalone CLI Pipeline &amp; Automated Tests", styles["SectionTitle"]))
    story.append(make_code_box(
        "# Standalone CLI capture, extraction, and watch-mode inference:\n"
        "python src/capture_live.py --duration 60\n"
        "python src/feature_extractor.py\n"
        "python src/live_predict.py --watch --interval 5\n\n"
        "# Automated backend verifier (health, CICIDS CSV, validation, live start/stop):\n"
        "python webapp/test_verifier.py",
        styles
    ))

    story.append(Spacer(1, 10))
    story.append(make_callout(
        "<b>Key Operational Note:</b> Always run <i>ddos_main.py</i> from the project root with an explicit <i>--data</i> path "
        "(or from inside <i>src/</i> where the default <i>../data/...</i> relative path resolves). Ensure the PowerShell window "
        "running <i>webapp/app.py</i> has Administrator privileges so Npcap packet sniffing and Windows Firewall <i>netsh</i> rules succeed.",
        styles, bg=WARN_BG, border=WARN_BORDER
    ))

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"[OK] Generated PDF: {PDF_OUT}")


if __name__ == "__main__":
    build_pdf()
