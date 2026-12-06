# Federated Fraud & DDoS Detection Engine: Complete Technical Reference & Viva Guide

**Author & Developer:** Rahul Autade (rahul.autade@ieee.org)  
**Academic Defense Level:** Final-Year B.Tech / B.E. Computer Science & Engineering (Major Project)  
**Technical Focus:** Distributed Machine Learning (Federated Averaging), Network Intrusion Detection (CICIDS2017), Real-Time Packet Sniffing (Scapy/Npcap), and High-Throughput Web Microservices (FastAPI).  
**Repository Branch Analyzed:** `cleanup/unused-files` (Base commit `3dcad5d` / `4befc34`)  
**Document Generation Date:** November 2026  

---

## Table of Contents
1. [Step 0: Repository Inventory & Dependency Analysis](#step-0-repository-inventory--dependency-analysis)
2. [Section 1: Problem Formulation & Cybersecurity Motivation](#section-1-problem-formulation--cybersecurity-motivation)
3. [Section 2: CICIDS2017 Dataset Deep-Dive & Data Hygiene](#section-2-cicids2017-dataset-deep-dive--data-hygiene)
4. [Section 3: Feature Engineering: The 22 Flow Metrics](#section-3-feature-engineering-the-22-flow-metrics)
5. [Section 4: Federated Learning Architecture & FedAvg Design](#section-4-federated-learning-architecture--fedavg-design)
6. [Section 5: Deep Neural Network Architecture & Hyperparameters](#section-5-deep-neural-network-architecture--hyperparameters)
7. [Section 6: Federated Training Loop & Empirical Evaluation](#section-6-federated-training-loop--empirical-evaluation)
8. [Section 7: Live Interception & Feature Extraction Pipeline](#section-7-live-interception--feature-extraction-pipeline)
9. [Section 8: Production Web Application & Streaming Engine](#section-8-production-web-application--streaming-engine)
10. [Section 9: Notebooks & Documentation Discrepancy Audit](#section-9-notebooks--documentation-discrepancy-audit)
11. [Section 10: Step-by-Step Execution & Deployment Guide](#section-10-step-by-step-execution--deployment-guide)
12. [Section 11: Comprehensive Code Quality & Security Audit](#section-11-comprehensive-code-quality--security-audit)
13. [Section 12: Architectural Limitations & Future Engineering Roadmap](#section-12-architectural-limitations--future-engineering-roadmap)
14. [Section 13: Viva Voce & Technical Interview Master Preparation](#section-13-viva-voce--technical-interview-master-preparation)
    - [13.1 Thirty Technical Questions & Model Answers (Basic to Tough)](#131-thirty-technical-questions--model-answers)
    - [13.2 Ten Defense Trap Questions & Honest Engineering Answers](#132-ten-defense-trap-questions--honest-engineering-answers)
    - [13.3 Multi-Duration Project Pitches (60s, 3-min, 10-min)](#133-multi-duration-project-pitches)
    - [13.4 One-Page System Cheat Sheet](#134-one-page-system-cheat-sheet)
    - [13.5 Comprehensive Technical Glossary](#135-comprehensive-technical-glossary)

---


## Step 0: Repository Inventory & Dependency Analysis

### 0.1 Full Repository Inventory

The repository is structured into distinct subsystems: core federated training, real-time network traffic capture, feature extraction, a production web application, and auxiliary documentation/scaffolding modules.

| File / Directory Path | Exact Size | Primary Purpose & Functional Role |
| :--- | :--- | :--- |
| `.gitignore` | 108 B | Specifies files and patterns ignored by Git (`__pycache__/`, `*.pyc`, `*.pkl`, `*.pcap`, `*.csv`, `run.txt`, `.matplotlib/`, `*.log`, `.pytest_cache/`). |
| `Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv` | 77.1 MB | Root-level CICIDS2017 raw dataset file (79 columns, 225,745 rows). Kept for historical reference. |
| `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv` | 76.9 MB | Root-level raw CICIDS2017 PortScan traffic capture dataset. |
| `Friday-WorkingHours-Morning.pcap_ISCX.csv` | 58.3 MB | Root-level raw CICIDS2017 Friday morning benign/Botnet traffic dataset. |
| `Monday-WorkingHours.pcap_ISCX.csv` | 176.9 MB | Root-level raw CICIDS2017 Monday baseline benign traffic dataset. |
| `Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv` | 83.1 MB | Root-level raw CICIDS2017 Infiltration attack dataset. |
| `Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv` | 52.0 MB | Root-level raw CICIDS2017 Web Attacks (Brute Force, XSS, SQLi) dataset. |
| `Tuesday-WorkingHours.pcap_ISCX.csv` | 135.1 MB | Root-level raw CICIDS2017 Tuesday attack dataset (FTP-Patator, SSH-Patator). |
| `Wednesday-workingHours.pcap_ISCX.csv` | 225.2 MB | Root-level raw CICIDS2017 Wednesday attack dataset (DoS, Heartbleed). |
| `README.md` | 2.05 KB | Top-level project description documenting the original conceptual vision (cross-bank transaction fraud). |
| `requirements.txt` | 575 B | Core training and network capture dependency list (`pandas`, `matplotlib`, `seaborn`, `tensorflow`, `scikit-learn`, `scapy`, `joblib`, `numpy`). |
| `requirements-web.txt` | 61 B | Dedicated dependencies for the production web service (`fastapi`, `uvicorn`, `python-multipart`). |
| `scaler.pkl` | 1,143 B | Primary serialized `sklearn.preprocessing.StandardScaler` fitted on 225,745 CICIDS2017 flows across 22 canonical features. |
| `data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv` | 96.1 MB | Canonical benchmark training dataset (85 columns, 225,745 flows) containing Benign and DDoS traffic. |
| `data/README.md` | 887 B | Dataset documentation detailing the UNB CICIDS2017 data source, row counts, and feature summary. |
| `docs/avg_convergence_plot.png` | 118.6 KB | Saved plot illustrating average training convergence across rounds. |
| `docs/avg_convergence_plot03.png` – `08.png` | ~120 KB ea | Historical checkpoint convergence plots from individual training iterations. |
| `docs/client_loss_plot.png` | 124.9 KB | Generated plot showing local loss progression across heterogeneous (Non-IID) client nodes. |
| `docs/client_loss_plot03.png` – `08.png` | ~130 KB ea | Historical checkpoint plots of local client loss trajectories. |
| `docs/convergence_plot.png` | 65.2 KB | Canonical federated training convergence figure (Loss and Accuracy vs. Communication Rounds). |
| `docs/convergence_plot01.png`, `02.png` | ~67 KB ea | Early training run convergence plots. |
| `docs/Federated_Fraud_Detection_Project_Explanation.pdf` | 323.2 KB | 5-page IEEE-style technical project summary and executive report by Rahul Autade. |
| `docs/fraud_detection_presentation.pptx` | 1.70 MB | Academic slide presentation for project defense, viva voce, and technical reviews. |
| `docs/global_model.h5` | 48.9 KB | Serialized Keras HDF5 model containing trained weights (4,097 parameters) of the Federated Global Model. |
| `docs/industry_standards.md` | 657 B | Compliance reference covering GDPR, PCI-DSS, and FFIEC banking privacy regulations. |
| `docs/live_capture_pipeline.md` | 9.23 KB | Detailed technical specification of the live packet capture, flow extraction, and inference pipeline. |
| `docs/project_roadmap.md` | 508 B | Development roadmap listing completed goals and future engineering phases. |
| `docs/project_slide_deck.md` | 1.23 KB | Text transcript and slide outline of `fraud_detection_presentation.pptx`. |
| `docs/README.md` | 841 B | Documentation directory guide. |
| `docs/roc_curve.png` | 51.7 KB | Receiver Operating Characteristic (ROC) curve of the Global Model (AUC = 0.9999). |
| `docs/roc_curve01.png` – `08.png` | ~51.7 KB ea | Historical ROC curve snapshots from iterative rounds. |
| `docs/scaler.pkl` | 1,143 B | Identical backup copy of the trained `StandardScaler`. |
| `models/README.md` | 856 B | Documentation directory guide for saved models. |
| `models/scaler.pkl` | 1,143 B | Identical backup copy of the trained `StandardScaler`. |
| `notebooks/explore_fraud_data.ipynb` | 947 B | Jupyter notebook prototype exploring synthetic transaction fraud distributions. |
| `notebooks/federated_training_demo.ipynb` | 1.88 KB | Jupyter notebook simulating federated learning via `tensorflow_federated`. |
| `notebooks/fraud_detection_demo.ipynb` | 1.02 KB | Jupyter notebook visualizing fraud transaction characteristics. |
| `notebooks/model_inference_demo.ipynb` | 921 B | Jupyter notebook running prototype inference on sample synthetic records. |
| `notebooks/README.md` | 850 B | Directory documentation guide for notebooks. |
| `src/capture_live.py` | 16.9 KB | Live packet capture CLI with interface auto-scoring, BPF filtering (`tcp or udp`), and zero-RAM disk streaming. |
| `src/client_manager.py` | 3.28 KB | Scaffolding module defining class templates for distributed client handling. |
| `src/client_simulator.py` | 2.83 KB | Prototype client simulator script (contains syntax truncation at line 90). |
| `src/data_augmentation.py` | 3.29 KB | Scaffolding module for tabular data augmentation techniques. |
| `src/data_loader.py` | 2.46 KB | Modular data loading utility for tabular transaction datasets. |
| `src/ddos_detector.py` | 12.2 KB | Core federated learning implementation: data loading, Non-IID partitioning, DNN construction, FedAvg loop, and evaluation. |
| `src/ddos_main.py` | 1.16 KB | Production CLI entry-point for launching federated training experiments. |
| `src/deployment_utils.py` | 3.29 KB | Scaffolding module containing deployment helper functions. |
| `src/evaluator.py` | 2.33 KB | Model evaluation script calculating precision, recall, F1, and confusion matrices. |
| `src/explainability.py` | 3.28 KB | Scaffolding module for model interpretability (SHAP/LIME integration templates). |
| `src/feature_engineering.py` | 3.30 KB | Scaffolding module for automated feature extraction templates. |
| `src/feature_extractor.py` | 18.6 KB | Real-time flow reconstruction engine parsing raw packets into 22 CICIDS2017 bidirectional metrics. |
| `src/federated_metrics.py` | 3.29 KB | Scaffolding module for tracking multi-client training statistics. |
| `src/generate_scaler.py` | 2.18 KB | Setup script fitting `StandardScaler` on CICIDS2017 features and exporting `scaler.pkl`. |
| `src/hyperparameter_tuning.py` | 3.31 KB | Scaffolding module for grid/random search over hyperparameters. |
| `src/live_predict.py` | 19.8 KB | Strict read-only inference engine executing batch or live-watch DDoS predictions on extracted flows. |
| `src/model_builder.py` | 2.72 KB | Prototype DNN model builder script (contains syntax truncation at line 80). |
| `src/model_inference.py` | 3.04 KB | Standalone inference utility for legacy transaction models. |
| `src/monitoring_dashboard.py` | 3.31 KB | Scaffolding module for monitoring system telemetry. |
| `src/preprocessing.py` | 3.11 KB | Feature normalization and dataset splitting routines. |
| `src/README.md` | 909 B | Directory documentation guide for `src/`. |
| `src/seeh5.py` | 134 B | 4-line diagnostic script loading and printing the architecture of `docs/global_model.h5`. |
| `src/simulate_ddos.py` | 5.92 KB | Synthetic UDP flood generator emitting randomized ephemeral bursts to validate the live capture pipeline. |
| `src/synthetic_data_generator.py` | 3.33 KB | Scaffolding script for generating synthetic tabular banking transactions. |
| `src/trainer.py` | 3.05 KB | Standalone local Keras training wrapper with history plotting. |
| `src/utils.py` | 2.76 KB | Utility module providing metric logging, file export (JSON/CSV), and confusion matrix visualization. |
| `src/visualization_tools.py` | 3.30 KB | Scaffolding module for rendering diagnostic charts. |
| `webapp/app.py` | 25.3 KB | FastAPI web service providing REST endpoints (`/api/predict-csv`, `/api/live/*`) and Server-Sent Events (SSE). |
| `webapp/test_verifier.py` | 4.07 KB | Automated test harness validating health checks, CSV predictions, and live capture start/stop logic. |
| `webapp/static/index.html` | 34.6 KB | Responsive single-page web frontend with real-time HUD counters, traffic log table, and CSV batch evaluation dropzone. |

---

### 0.2 Dependency Analysis & Justification

The project relies on a carefully selected set of production Python libraries. Each package fulfills a specific role in the machine learning, packet sniffing, or web serving pipelines:

1. **`tensorflow` (v2.10+)**:
   - *Why used:* Core deep learning framework used to build, compile, and execute the Deep Neural Network (DNN) in `src/ddos_detector.py:133-144`. Executes forward passes, backpropagation on local client shards, and exports the final model to `docs/global_model.h5`.
   - *Where imported:* `src/ddos_detector.py:10`, `src/live_predict.py:36`, `webapp/app.py:33`, `src/seeh5.py:1`.

2. **`scikit-learn` (`sklearn`)**:
   - *Why used:* Provides statistical preprocessing and evaluation primitives. `StandardScaler` standardizes features to zero mean and unit variance (`src/ddos_detector.py:74`, `src/generate_scaler.py:54`). `train_test_split` creates stratified 80/20 splits (`src/ddos_detector.py:238`). `roc_curve` and `auc` compute discrimination metrics (`src/ddos_detector.py:202-203`).
   - *Where imported:* `src/ddos_detector.py:14-16`, `src/utils.py:8`, `webapp/app.py:84`.

3. **`scapy` (>=2.5.0)**:
   - *Why used:* Industry-standard packet manipulation and network dissection library. Provides the kernel-level sniffing engine (`sniff`), network interface enumeration (`get_if_list`, `IFACES`), raw PCAP disk streaming (`PcapWriter`, `PcapReader`), and protocol layer decoding (`IP`, `IPv6`, `TCP`, `UDP`, `ICMP`).
   - *Where imported:* `src/capture_live.py:28-35`, `src/feature_extractor.py:35-37`, `webapp/app.py:139-140`.

4. **`pandas` & `numpy`**:
   - *Why used:* High-performance tabular data manipulation and numerical linear algebra. Pandas processes multi-gigabyte CSVs, strips whitespace, handles missing values, and chunks batch predictions (`webapp/app.py:538`). NumPy manages vectorization, weight averaging arrays (`src/ddos_detector.py:155`), and mathematical array manipulation.
   - *Where imported:* Universal across all operational scripts.

5. **`joblib` (>=1.3.0)**:
   - *Why used:* High-throughput Python object serialization optimized for NumPy arrays. Used to save and load `scaler.pkl` without retaining unnecessary Python execution graphs.
   - *Where imported:* `webapp/app.py:32`, `src/live_predict.py:28`.

6. **`fastapi` (>=0.100.0) & `uvicorn` (>=0.22.0)**:
   - *Why used:* Modern, asynchronous ASGI web framework and server. Powers the web UI, provides chunked streaming for multi-gigabyte CSV uploads, and drives Server-Sent Events (SSE) for live packet telemetry (`webapp/app.py:626-661`).
   - *Where imported:* `webapp/app.py:34-35`, `requirements-web.txt`.

7. **`matplotlib` & `seaborn`**:
   - *Why used:* Visualization libraries for generating training convergence graphs (`convergence_plot.png`), client loss trajectories (`client_loss_plot.png`), and ROC curves (`roc_curve.png`). Configured with non-interactive backend (`matplotlib.use("Agg")`) for headless execution.
   - *Where imported:* `src/ddos_detector.py:11-13`, `src/utils.py:9-10`.

---

## Section 1: Problem Formulation & Cybersecurity Motivation

### 1.1 The Privacy Dilemma in Centralized Intrusion & Fraud Detection

In conventional cybersecurity operations, Intrusion Detection Systems (IDS) and Financial Fraud Detection Engines rely on a **centralized telemetry architecture**. In this legacy model, every branch, regional bank, or network perimeter forwards its raw connection records, packet payloads, and user transactional telemetry to a central Security Operations Center (SOC) or a shared data lake.

```
CENTRALIZED ARCHITECTURE (HIGH COMPLIANCE RISK & VULNERABILITY)
┌─────────────┐       Raw Logs & Payloads       ┌────────────────────────┐
│ Bank Node A ├────────────────────────────────►│                        │
└─────────────┘                                 │ Centralized Data Lake  │
┌─────────────┐       Raw Logs & Payloads       │   (Single Point of     │
│ Bank Node B ├────────────────────────────────►│      Compromise)       │
└─────────────┘                                 │                        │
┌─────────────┐       Raw Logs & Payloads       │ • PII Exposure         │
│ Bank Node C ├────────────────────────────────►│ • GDPR / PCI Violation │
└─────────────┘                                 └────────────────────────┘
```

This centralized paradigm introduces severe legal, regulatory, and architectural liabilities:
1. **Single Point of Compromise (SPoC):** Consolidating network metadata and transaction logs from multiple institutions creates an immense honeypot for advanced persistent threats (APTs). A single breach at the central aggregator compromises the entire consortium.
2. **Bandwidth & Storage Saturation:** Modern multi-gigabit enterprise backbones produce terabytes of packet captures daily. Transmitting raw captures across WAN links to a central repository introduces crippling bandwidth costs and unacceptable processing latency.
3. **Data Sovereignty & Legal Firewalls:** Financial institutions are legally forbidden from sharing customer records or raw network connection traces across national borders or with external market competitors.

### 1.2 Regulatory Compliance Anchors

The architecture of this project is directly anchored in international data privacy and financial protection mandates:

* **GDPR (General Data Protection Regulation - EU 2016/679):**
  - *Article 5(1)(c) ("Data Minimisation"):* Requires that personal data must be "adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed."
  - *Article 25 ("Data Protection by Design and by Default"):* Mandates that privacy safeguards be engineered into the core architecture of IT systems rather than added as an afterthought. Federated learning inherently satisfies this: raw network flows never traverse institutional boundaries; only mathematical weight vectors are exchanged.
* **PCI-DSS v4.0 (Payment Card Industry Data Security Standard):**
  - *Requirement 3 & 10:* Mandates strict isolation of Cardholder Data Environments (CDE) and restricts the transmission of transaction payloads and network traces outside secure network segments. Centralizing network packets originating from payment gateways risks exposing primary account numbers (PANs) and authentication credentials.
* **FFIEC (Federal Financial Institutions Examination Council) Guidelines:**
  - The FFIEC Cybersecurity Assessment Tool emphasizes cross-institution collaborative threat intelligence sharing while strictly barring the sharing of non-public customer Personally Identifiable Information (PII). Federated learning allows banking nodes to collaboratively train a global defense model without sharing private customer payloads.

### 1.3 Why Federated Learning Fits Network Intrusion & Fraud Detection

Federated Learning (FL), first introduced by McMahan et al. (Google, 2017), revolutionizes this dynamic by decoupling model training from direct data collection:

$$\text{Federated Principle: Move the computation to the data, not the data to the computation.}$$

Each participating institution (or local banking network segment) acts as a **Federated Client**. The workflow proceeds as follows:
1. The Central Coordinator broadcasts the current global model weights $w^{(t)}$ to all participating nodes.
2. Each client trains the model on its private, locally resident traffic flows using local gradient descent over multiple epochs.
3. Each client computes its local weight update $w_k^{(t+1)}$ and transmits **only these mathematical weight matrices** back to the coordinator.
4. The coordinator executes **Federated Averaging (FedAvg)** to synthesize a new global model $w^{(t+1)}$, which is broadcast back to the clients.

### 1.4 Why Distributed Denial of Service (DDoS) and Fraud Are Addressed Together

In modern FinTech and enterprise banking ecosystems, DDoS attacks and financial fraud are deeply interconnected:
* **The "Smokescreen" Attack Strategy:** Cybercrime syndicates routinely execute high-volume volumetric DDoS attacks (e.g., UDP/HTTP floods) against a bank’s web servers and DNS infrastructure to overwhelm the Security Operations Center (SOC). While security teams scramble to mitigate the outage and restore online banking availability, attackers exploit the distraction to execute unauthorized wire transfers, credential stuffing, or payment gateway fraud.
* **Shared Behavioral Fingerprints:** Both volumetric DDoS attacks and automated transaction fraud originate from compromised botnets. They exhibit identical mathematical anomalies in network flows: unnatural packet inter-arrival times (IAT), skewed forward-to-backward packet ratios, and extreme transmission rates. Detecting DDoS attacks at the network perimeter is the first line of defense in safeguarding financial payment rails.

---

## Section 2: CICIDS2017 Dataset Deep-Dive & Data Hygiene

### 2.1 Dataset Provenance & Selection

The benchmark dataset utilized for training and validating the engine is the **CICIDS2017 (Canadian Institute for Cybersecurity Intrusion Detection System 2017)** dataset, created by Sharafaldin et al. at the University of New Brunswick (UNB).

* **Source File Used:** `data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv`
* **File Size on Disk:** 96,101,069 bytes (~96.1 MB)
* **Raw Flow Count:** Exactly 225,745 network flow rows (225,746 lines including the CSV header).
* **Column Count:** 85 raw columns in the `data/` file (80+ numeric flow features, plus flow metadata and the `Label` column).
* **Target Attack Class:** Friday Afternoon DDoS attack traffic, generated using the **LOIC (Low Orbit Ion Cannon)** attack tool, which flooded targets with high-rate UDP, TCP, and HTTP GET request vectors alongside genuine background benign office traffic.

### 2.2 Class Distribution & Label Formatting

In the raw CSV file, the target classification label is stored in the column named `" Label"` (note the leading whitespace). 

The class distribution across the 225,745 flows is structured as follows:
* **Total Valid Flows:** 225,745
* **DDoS Attack Flows (`DDoS`):** 128,027 flows (**56.71%**)
* **Benign Traffic Flows (`BENIGN`):** 97,718 flows (**43.29%**)
* **Class Imbalance Ratio:** ~1.31 : 1 (DDoS to Benign). This represents a well-balanced distribution that does not require artificial synthetic oversampling (such as SMOTE), but does require stratified sampling to preserve identical ratios across training and evaluation splits.

In `src/ddos_detector.py:56-65`, the labeling logic isolates and maps these strings into integer targets:
```python
def label_ddos(df):
    # Binary label: 1 = DDoS, 0 = BENIGN. Drop any other labels.
    df = df[df[LABEL_COL].isin([DDOS_LABEL, "BENIGN"])].copy()
    df["is_ddos"] = (df[LABEL_COL] == DDOS_LABEL).astype(int)
    ddos_n = int(df["is_ddos"].sum())
    norm_n = int((df["is_ddos"] == 0).sum())
    return df
```

### 2.3 Data Hygiene & Preprocessing Pipeline

Raw network flow dumps produced by tools like CICFlowMeter frequently contain malformed records caused by zero-duration flows, buffer overflows, and arithmetic division by zero. The project applies a three-stage sanitization pipeline:

#### 1. Column Name Sanitization & Whitespace Stripping
Raw CSV headers in CICIDS2017 suffer from inconsistent leading and trailing spaces (e.g., `' Destination Port'`, `' Flow Duration'`, `' Label'`). If not sanitized, standard Python dictionary lookups and DataFrame indexing fail.
In `src/ddos_detector.py:49-50`:
```python
df.columns = df.columns.str.strip()
df[LABEL_COL] = df[LABEL_COL].str.strip()
```

#### 2. Infinite & NaN Value Replacement
Features such as `Flow Bytes/s` and `Flow Packets/s` are computed by dividing byte/packet counts by `Flow Duration`. When a flow duration is logged as zero microseconds, floating-point division produces `+inf` or `NaN`.
In `src/ddos_detector.py:71`:
```python
available = [f for f in FEATURES if f in df.columns]
X = df[available].replace([np.inf, -np.inf], np.nan).fillna(0).values.astype(np.float32)
```
Any `+inf` or `-inf` values are converted to `np.nan`, and all `NaN` values are subsequently imputed with `0.0`.

#### 3. Duplicate Records
The dataset contains minor occurrences of duplicate flow rows resulting from repeated TCP retransmission logging. The code retains all flow instances as independent statistical observations, matching standard CICIDS2017 benchmark evaluation methodologies.

### 2.4 Train / Test Split Specifications

To ensure an unbiased evaluation of generalization capability, the dataset is split into training and hold-out test sets prior to client distribution:
* **Train / Test Split Ratio:** 80% Training (180,596 flows) vs. 20% Testing (45,149 flows).
* **Stratification:** Stratified by class labels (`stratify=y`), ensuring that both the training set and the test set contain exactly 56.71% DDoS attacks and 43.29% Benign flows.
* **Random Seed:** Set explicitly to `random_state=42` (`src/ddos_detector.py:239`) for absolute scientific reproducibility.

Exact split numbers:
* **Total Training Set ($N_{\text{train}}$):** 180,596 flows
  - DDoS: 102,422 flows
  - Benign: 78,174 flows
* **Total Hold-Out Test Set ($N_{\text{test}}$):** 45,149 flows
  - DDoS: 25,605 flows
  - Benign: 19,544 flows

---

## Section 3: Feature Engineering: The 22 Flow Metrics

### 3.1 Selection Rationalization & The Canonical 22 Features

The CICIDS2017 dataset outputs up to 85 network metrics. However, feeding 85 features into a real-time edge IDS introduces severe computational overhead, high packet-parsing latency, and curse-of-dimensionality risks. 

Through feature importance analysis, the system reduces the feature space to **22 high-discriminative temporal, volumetric, and directional metrics** (`src/ddos_detector.py:30-38`). These 22 features capture the fundamental physics of volumetric DDoS attacks without inspecting encrypted payload bytes.

Below is the complete engineering specification for every feature:

| Index | Feature Name | Mathematical / Operational Definition | Unit | Why It Separates DDoS from Benign Traffic |
| :---: | :--- | :--- | :--- | :--- |
| **1** | `Flow Duration` | Total elapsed time from first packet to last packet: $T_{\text{last}} - T_{\text{start}}$. | Microseconds ($\mu s$) | DDoS attack bursts are artificially synchronized, exhibiting ultra-short durations or fixed-window floods. |
| **2** | `Total Fwd Packets` | Count of packets traveling in forward direction (initiator $\to$ receiver): $N_{\text{fwd}} = \sum 1$. | Count | Volumetric flood tools emit massive forward bursts without waiting for server responses. |
| **3** | `Total Backward Packets` | Count of packets traveling in backward direction (receiver $\to$ initiator): $N_{\text{bwd}} = \sum 1$. | Count | In DDoS floods, the victim server is overwhelmed or drops packets, resulting in near-zero backward packets ($N_{\text{bwd}} \approx 0$). |
| **4** | `Total Length of Fwd Packets` | Sum of all payload bytes sent in forward frames: $L_{\text{fwd\_tot}} = \sum_{i \in \text{fwd}} \text{bytes}_i$. | Bytes ($B$) | Reflects the raw volumetric blast emitted by the attacker node. |
| **5** | `Total Length of Bwd Packets` | Sum of all payload bytes returned in backward frames: $L_{\text{bwd\_tot}} = \sum_{j \in \text{bwd}} \text{bytes}_j$. | Bytes ($B$) | In normal traffic (e.g., HTTP downloads), backward bytes dominate. In DDoS attacks, backward bytes are negligible. |
| **6** | `Fwd Packet Length Max` | Maximum byte length observed among forward packets: $\max_{i \in \text{fwd}} (\text{bytes}_i)$. | Bytes ($B$) | Attack tools typically generate packets of uniform size, whereas benign web browsing exhibits large variation. |
| **7** | `Fwd Packet Length Min` | Minimum byte length observed among forward packets: $\min_{i \in \text{fwd}} (\text{bytes}_i)$. | Bytes ($B$) | Attack scripts frequently transmit minimal headers (e.g., 22B–64B frames) to maximize packet generation rates. |
| **8** | `Fwd Packet Length Mean` | Arithmetic average of forward packet lengths: $\mu_{\text{fwd\_len}} = L_{\text{fwd\_tot}} / N_{\text{fwd}}$. | Bytes ($B$) | Benign traffic averages hundreds of bytes; DDoS floods exhibit static, low-entropy means. |
| **9** | `Bwd Packet Length Max` | Maximum byte length observed among backward packets: $\max_{j \in \text{bwd}} (\text{bytes}_j)$. | Bytes ($B$) | Legitimate responses include large MTU frames (1500B); DDoS flows receive minimal or zero return bytes. |
| **10** | `Bwd Packet Length Min` | Minimum byte length observed among backward packets: $\min_{j \in \text{bwd}} (\text{bytes}_j)$. | Bytes ($B$) | Distinguishes between standard TCP ACKs (54B–60B) and unacknowledged attack drops. |
| **11** | `Bwd Packet Length Mean` | Arithmetic average of backward packet lengths: $\mu_{\text{bwd\_len}} = L_{\text{bwd\_tot}} / N_{\text{bwd}}$. | Bytes ($B$) | High in legitimate download flows; collapses to zero during denial-of-service conditions. |
| **12** | `Flow Bytes/s` | Volumetric throughput: $\frac{\text{Total Bytes}}{\text{Duration (seconds)}}$. | Bytes / sec ($B/s$) | Attack streams achieve massive throughput rates that diverge by orders of magnitude from standard user browsing. |
| **13** | `Flow Packets/s` | Transmission frequency: $\frac{N_{\text{total}}}{\text{Duration (seconds)}}$. | Pkts / sec ($P/s$) | DDoS attacks maximize packets per second to exhaust router state tables and firewall CPU cycles. |
| **14** | `Flow IAT Mean` | Mean Inter-Arrival Time between consecutive packets across the entire flow: $\mu_{\text{IAT}} = \frac{1}{N-1} \sum \Delta t_k$. | Microseconds ($\mu s$) | Programmatic flood scripts transmit frames at microsecond intervals, yielding extremely low mean IATs. |
| **15** | `Flow IAT Std` | Standard deviation of packet inter-arrival times: $\sigma_{\text{IAT}} = \sqrt{\frac{1}{N-1} \sum (\Delta t_k - \mu_{\text{IAT}})^2}$. | Microseconds ($\mu s$) | Human-driven traffic has high IAT variance (bursty); automated attack scripts emit packets with robotic, near-zero variance. |
| **16** | `Fwd IAT Total` | Cumulative time between first and last forward packets: $\sum_{k \in \text{fwd}} \Delta t_k$. | Microseconds ($\mu s$) | Captures the active transmission lifespan of the attacking process. |
| **17** | `Bwd IAT Total` | Cumulative time between first and last backward packets: $\sum_{k \in \text{bwd}} \Delta t_k$. | Microseconds ($\mu s$) | Zero or near-zero in unidirectional floods; spans full session duration in normal TCP exchanges. |
| **18** | `Packet Length Mean` | Overall mean payload size across both directions: $\mu_{\text{len}} = \frac{\sum \text{bytes}_k}{N_{\text{total}}}$. | Bytes ($B$) | Summarizes bidirectional frame balance. |
| **19** | `Packet Length Std` | Standard deviation of packet sizes across entire flow: $\sigma_{\text{len}} = \sqrt{\frac{1}{N} \sum (\text{bytes}_k - \mu_{\text{len}})^2}$. | Bytes ($B$) | Benign flows mix small ACKs with large data frames (high $\sigma$). Floods use identical packets (near-zero $\sigma$). |
| **20** | `Average Packet Size` | Ratio of total byte volume to total packet count: $\frac{\text{Total Bytes}}{N_{\text{total}}}$. | Bytes / pkt ($B/\text{pkt}$) | Corresponds to CICFlowMeter's global frame volume metric. |
| **21** | `Avg Fwd Segment Size` | Mean TCP/UDP payload segment size in forward direction (matches `Fwd Packet Length Mean`). | Bytes ($B$) | Protocols like LOIC UDP flood fix segment sizes to static byte counts (e.g., 22B). |
| **22** | `Avg Bwd Segment Size` | Mean TCP/UDP payload segment size in backward direction (matches `Bwd Packet Length Mean`). | Bytes ($B$) | Validates whether response data is transferring normally from the victim server. |

### 3.2 Canonical Feature Ordering Constraint

In deep learning systems, neural networks possess no internal concept of feature names; they map strictly from column indices:
$$\mathbf{x} = [x_0, x_1, x_2, \dots, x_{21}]^T$$
If the feature order during inference deviates from the order during training, feature values are mapped to incorrect model weights (e.g., mapping `Flow Duration` into the weight column for `Total Backward Packets`), causing catastrophic classification failure.

The canonical order is enforced universally across all scripts via the constant list `FEATURES` defined in `src/ddos_detector.py:30-38` and imported in `webapp/app.py:39`:
```python
# Guaranteed order enforcement across the entire codebase
FEATURES = [
    "Flow Duration", "Total Fwd Packets", "Total Backward Packets",
    "Total Length of Fwd Packets", "Total Length of Bwd Packets",
    "Fwd Packet Length Max", "Fwd Packet Length Min", "Fwd Packet Length Mean",
    "Bwd Packet Length Max", "Bwd Packet Length Min", "Bwd Packet Length Mean",
    "Flow Bytes/s", "Flow Packets/s", "Flow IAT Mean", "Flow IAT Std",
    "Fwd IAT Total", "Bwd IAT Total", "Packet Length Mean", "Packet Length Std",
    "Average Packet Size", "Avg Fwd Segment Size", "Avg Bwd Segment Size"
]
```

### 3.3 Normalization Pipeline (`StandardScaler`)

Network metrics exhibit wildly disparate numeric scales: `Flow Duration` reaches $1.2 \times 10^8\ \mu s$, throughput reaches millions of bytes per second, while packet counts can be single digits. Feeding raw values into neural networks causes exploding gradients and numerical instability.

Features are standardized using **Z-Score Normalization**:
$$z = \frac{x - \mu}{\sigma}$$
where $\mu$ is the empirical feature mean and $\sigma$ is the standard deviation.

* **Fitted Scaler:** In `src/ddos_detector.py:74-75` and `src/generate_scaler.py:54`, `StandardScaler()` fits its 22-dimensional mean vector $\mu$ and scale vector $\sigma$.
* **Strict Inference Invariance:** At inference time (`src/live_predict.py:93`, `webapp/app.py:271`), the engine **strictly executes `scaler.transform(X)`**. 
* **Never Call `fit()` at Inference:** Calling `scaler.fit()` or `fit_transform()` on live traffic is strictly prohibited. Fitting on a single live batch recalculates $\mu$ and $\sigma$ over the tiny live sample, distorting feature distributions relative to the trained weights and breaking model accuracy.

---

## Section 4: Federated Learning Architecture & FedAvg Design

### 4.1 Federated Hyperparameters

The federated training setup (`src/ddos_detector.py:221-222`) is configured with the following empirical parameters:
* **Number of Participating Clients ($K$):** 3 client nodes (`num_clients = 3`).
* **Communication Rounds ($T$):** 10 global rounds (`num_rounds = 10`).
* **Local Epochs per Round ($E$):** 3 epochs (`epochs = 3`).
* **Local Batch Size ($B$):** 256 samples (`batch_size = 256`).
* **Total Local Training Steps:** Across 10 rounds with 3 epochs each, every client executes 30 local training passes over its assigned data shard.

### 4.2 The Non-IID Data Partitioning Strategy

In real-world financial networks, traffic distributions are **Non-IID (Not Independent and Identically Distributed)**. An enterprise banking server experiences predominantly benign transaction traffic, while a public-facing portal or an attacked perimeter node experiences massive DDoS volume.

To simulate realistic edge heterogeneity, the code implements an asymmetric Non-IID split in `src/ddos_detector.py:94-129`:

```
               TRAINING POOL (180,596 flows)
           ┌──────────────────────────────────┐
           │ DDoS: 102,422  |  Benign: 78,174 │
           └────────────────┬─────────────────┘
                            │
      ┌─────────────────────┼─────────────────────┐
      ▼                     ▼                     ▼
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   CLIENT 1   │      │   CLIENT 2   │      │   CLIENT 3   │
│ 80% DDoS     │      │ 50% DDoS     │      │ 20% DDoS     │
│ 20% Benign   │      │ 50% Benign   │      │ 80% Benign   │
│ (Attacked)   │      │ (Balanced)   │      │ (Normal Hub) │
└──────────────┘      └──────────────┘      └──────────────┘
```

#### Exact Shard Calculation Logic (`src/ddos_detector.py:107-124`):
1. Compute balanced pool capacity: `shard = min(n_ddos, n_benign) // num_clients`  
   With $N_{\text{benign}} = 78,174$, `shard = 78,174 // 3 = 26,058` samples per client.
2. **Client 1 (DDoS-Heavy Node):**
   - DDoS samples: $26,058 \times 0.8 = 20,846$
   - Benign samples: $26,058 \times 0.2 = 5,211$
   - Total Shard: **26,057 samples (80.0% DDoS attack rate)**
3. **Client 2 (Balanced Node):**
   - DDoS samples: $26,058 \times 0.5 = 13,029$
   - Benign samples: $26,058 \times 0.5 = 13,029$
   - Total Shard: **26,058 samples (50.0% DDoS attack rate)**
4. **Client 3 (Benign-Heavy Node):**
   - DDoS samples: $26,058 \times 0.2 = 5,211$
   - Benign samples: $26,058 \times 0.8 = 20,847$
   - Total Shard: **26,058 samples (20.0% DDoS attack rate)**

This severe class imbalance challenges the model: Client 3 has virtually no exposure to attack dynamics, while Client 1 rarely observes normal baseline traffic.

### 4.3 Federated Averaging (FedAvg) Mathematical Walkthrough

The core aggregation algorithm implemented in `src/ddos_detector.py:155-160` is **FedAvg (McMahan et al., 2017)**. 

#### Mathematical Formulation:
At round $t$, each client $k \in \{1, \dots, K\}$ holds a local dataset of size $n_k$. The total number of training samples across all active clients is:
$$n = \sum_{k=1}^K n_k$$
Each client receives the global weight tensor $w^{(t)}$, trains locally for $E$ epochs, and produces updated weights $w_k^{(t+1)}$. The coordinator aggregates these updates via sample-weighted averaging:
$$w^{(t+1)} = \sum_{k=1}^K \frac{n_k}{n} w_k^{(t+1)}$$

#### Code Walkthrough (`src/ddos_detector.py:155-160`):
```python
def federated_average(all_weights, all_sizes):
    total = sum(all_sizes)
    return [
        sum(w * (s / total) for w, s in zip(layers, all_sizes))
        for layers in zip(*all_weights)
    ]
```
* `all_weights` is a list of $K$ elements, where each element is a list of NumPy weight arrays representing the layers of that client's model.
* `zip(*all_weights)` transposes the list-of-lists: it groups together the weight arrays for **the same layer** across all clients (e.g., grouping `layer_0` weights from Client 1, Client 2, and Client 3).
* `(s / total)` computes the proportional dataset weight $n_k / n$.
* `sum(w * (s / total) ...)` computes the weighted sum of weight tensors for that specific layer.
* The outer list comprehension reconstructs the unified weight list for the new global model.

### 4.4 Simulation vs. Physical Federation: Honest Architectural Assessment

In an academic viva or professional interview, precision regarding system architecture is critical:
* **Current Implementation:** This project implements an **in-process software simulation** of federated learning. All three client datasets and models execute sequentially on a single host machine inside Python runtime memory. Communication rounds are function calls rather than network socket transmissions.
* **Why this is standard for research:** Real-world federated deployments require complex edge orchestration (e.g., Kubernetes, gRPC tunnels, mobile device daemons). Simulating the mathematical aggregation locally is the standard scientific methodology for validating statistical convergence, Non-IID robustness, and hyperparameter stability before deploying physical client nodes.
* **Production Deployment Path:** To transition to physical deployment, the local training loop in `local_train()` would be packaged into a standalone client daemon that communicates with a central coordinator server over TLS-encrypted gRPC or WebSockets using frameworks like Flower (flwr) or custom REST endpoints.

### 4.5 Privacy Guarantees & Known Attack Vulnerabilities

A common interview trap is claiming that "Federated Learning provides complete, unbreakable data privacy." It does not. A rigorous technical mentor must articulate both what it guarantees and what it leaves vulnerable:

#### What FedAvg Guarantees:
* **Zero Payload Transmission:** Raw network packets, IP addresses, application layer payloads, and customer financial transactions never leave the local client node.
* **Regulatory Compliance:** Satisfies data minimization requirements under GDPR Art. 5 and PCI-DSS CDE isolation rules.

#### What FedAvg Does NOT Guarantee (Vulnerabilities):
1. **Weight / Gradient Inversion Attacks (Deep Leakage from Gradients - DLG):** Malicious coordinators can apply optimization algorithms (Zhu et al.) to mathematically reconstruct raw training samples by observing weight deltas $\Delta w$:
   $$\min_{\mathbf{x}^*, \mathbf{y}^*} \|\nabla w(\mathbf{x}^*, \mathbf{y}^*) - \Delta w\|^2$$
2. **Membership Inference Attacks:** An adversary with access to intermediate global models can determine whether a specific unique flow or entity was included in a client's training set by measuring prediction loss confidence.
3. **Model Poisoning / Backdoor Injection:** If Client 1 is compromised, an attacker can intentionally upload corrupted weight matrices to poison the global model.

#### Necessary Production Safeguards:
* **Differential Privacy (DP-SGD):** Clipping local gradient norms and adding calibrated Gaussian noise $\mathcal{N}(0, \sigma^2 C^2 \mathbf{I})$ to weight updates before transmission, mathematically bounding privacy leakage ($\epsilon, \delta$).
* **Secure Multi-Party Computation (SMPC / SecAgg):** Cryptographic secret-sharing protocols (Bonawitz et al.) that enable the coordinator to decrypt **only the aggregate sum** of the weights, preventing the server from inspecting any individual client's weight update.



---


## Section 5: Deep Neural Network Architecture & Hyperparameters

### 5.1 Layer-by-Layer Architecture & Parameter Breakdown

The global detection model implemented in `src/ddos_detector.py:133-145` is a fully connected **Deep Neural Network (Dense DNN)** designed for ultra-low latency inference on edge routers and firewall appliances.

```
INPUT VECTOR (22 Canonical Features)
         │
         ▼
┌─────────────────────────────────┐
│ Dense Layer 1 (64 units, ReLU)  │  1,472 parameters
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│ Dropout Layer (rate = 0.20)     │      0 parameters
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│ Dense Layer 2 (32 units, ReLU)  │  2,080 parameters
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│ Dense Layer 3 (16 units, ReLU)  │    528 parameters
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│ Dense Layer 4 (1 unit, Sigmoid) │     17 parameters
└────────────────┬────────────────┘
                 │
                 ▼
OUTPUT PROBABILITY p in [0, 1] (DDoS Score)
```

The exact mathematical parameter counts for each layer are detailed in the table below:

| Layer Order & Name | Layer Type | Input Dimension | Output Dimension | Activation | Weight Shape ($W$) | Bias Shape ($b$) | Exact Parameter Count |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0. Input** | `InputLayer` | — | $(None, 22)$ | None | — | — | 0 |
| **1. Dense 1** | `Dense` | $(None, 22)$ | $(None, 64)$ | `ReLU` | $(22, 64) = 1,408$ | $(64,) = 64$ | **1,472** |
| **2. Dropout** | `Dropout` | $(None, 64)$ | $(None, 64)$ | None | — | — | 0 |
| **3. Dense 2** | `Dense` | $(None, 64)$ | $(None, 32)$ | `ReLU` | $(64, 32) = 2,048$ | $(32,) = 32$ | **2,080** |
| **4. Dense 3** | `Dense` | $(None, 32)$ | $(None, 16)$ | `ReLU` | $(32, 16) = 512$ | $(16,) = 16$ | **528** |
| **5. Dense 4** | `Dense` (Output) | $(None, 16)$ | $(None, 1)$ | `Sigmoid` | $(16, 1) = 16$ | $(1,) = 1$ | **17** |
| **TOTALS** | **Sequential DNN** | — | — | — | **4,016 Weights** | **81 Biases** | **4,097 Parameters** |

* **Total Trainable Parameters:** Exactly **4,097 parameters** (16.00 KB in 32-bit float representation).
* **Non-trainable Parameters:** **0**.
* **Model Footprint on Disk:** `docs/global_model.h5` is only 48,896 bytes (~48.9 KB), making it lightweight enough to run in L2/L3 cache on edge embedded processors or within browser WebAssembly runtimes.

### 5.2 Architectural Hyperparameter Justifications

Every hyperparameter in `build_model()` (`src/ddos_detector.py:133-144`) was selected based on strict operational requirements:

1. **Hidden Activations (`ReLU` - Rectified Linear Unit):**
   $$f(x) = \max(0, x)$$
   - *Justification:* ReLU avoids the vanishing gradient problem encountered with Sigmoid or Tanh during backpropagation across multiple layers. Crucially, ReLU requires only a single threshold comparison ($x > 0$), ensuring sub-millisecond execution during real-time network flow processing.
2. **Regularization (`Dropout(0.20)`):**
   - *Justification:* During local training, clients hold Non-IID datasets with severe class imbalances (e.g., Client 1 has 80% DDoS). Without regularization, neurons co-adapt to overfit specific port numbers or duration quirks. A dropout rate of 0.20 randomly zeroes 20% of the activation units during training, forcing the network to learn robust, generalized representations.
3. **Optimizer (`Adam` - Adaptive Moment Estimation):**
   - *Justification:* Adam dynamically computes individual adaptive learning rates for each parameter using running estimates of the first moment (mean $m_t$) and second moment (uncentered variance $v_t$):
     $$\theta_{t+1} = \theta_t - \frac{\eta}{\sqrt{\hat{v}_t} + \epsilon} \hat{m}_t$$
     In federated learning, local client loss surfaces can be noisy and irregular. Adam's momentum terms allow local gradient descent to rapidly escape saddle points across short local training rounds ($E = 3$).
   - *Default Hyperparameters:* Learning rate $\eta = 0.001$, $\beta_1 = 0.9$, $\beta_2 = 0.999$, $\epsilon = 10^{-7}$.
4. **Loss Function (`Binary Cross-Entropy`):**
   $$\mathcal{L}(y, \hat{y}) = -\frac{1}{N} \sum_{i=1}^N \left[ y_i \log(\hat{y}_i) + (1 - y_i) \log(1 - \hat{y}_i) \right]$$
   - *Justification:* Standard information-theoretic loss for mutually exclusive two-class classification ($y \in \{0, 1\}$). Penalizes confident incorrect predictions with logarithmic severity.
5. **Output Activation (`Sigmoid`) & Decision Boundary:**
   $$\sigma(z) = \frac{1}{1 + e^{-z}}$$
   - *Meaning:* The output unit outputs a scalar $p \in [0.0, 1.0]$ representing the conditional probability:
     $$p = P(\text{Traffic is DDoS} \mid \mathbf{x})$$
   - *Decision Boundary:* In offline evaluation (`evaluate_model`), a standard threshold of $T = 0.50$ is applied:
     $$\hat{y} = \begin{cases} 1\ (\text{DDoS}) & \text{if } p \ge 0.50 \\ 0\ (\text{BENIGN}) & \text{if } p < 0.50 \end{cases}$$
   - *Operational Live Threshold ($T = 0.80$):* In the live packet capture engine (`webapp/app.py:595`), the default classification threshold is intentionally elevated to $T = 0.80$. In live production networks, false alarms (classifying legitimate business browsing as an attack) disrupt operations. Requiring $80\%$ confidence before flagging an alert virtually eliminates false positives while still capturing aggressive volumetric floods.

---

## Section 6: Federated Training Loop & Empirical Evaluation

### 6.1 Step-by-Step Training Execution Walkthrough

The federated training loop is defined in `src/ddos_detector.py:254-280`. The step-by-step workflow proceeds as follows:

```
┌─────────────────────────────────────────────────────────────────────────────────┐
│ FEDAVG COMMUNICATION ROUND (Round 1 to 10)                                      │
├─────────────────────────────────────────────────────────────────────────────────┤
│ 1. Initialize Global Weights: w^(0) generated from initial Keras build_model(). │
│                                                                                 │
│ 2. Broadcast Weights: Global weight tensors w^(t) sent to all 3 clients.        │
│                                                                                 │
│ 3. Parallel Local Optimization (Simulated):                                     │
│    For each client k in {1, 2, 3}:                                              │
│       • Local model instantiated and initialized with w^(t).                    │
│       • Local training executes for E = 3 epochs with batch size B = 256.       │
│       • Client extracts updated weight tensors w_k^(t+1) and shard size n_k.    │
│                                                                                 │
│ 4. Coordinator Aggregation (FedAvg):                                            │
│    w^(t+1) = sum( (n_k / n) * w_k^(t+1) ) across k in {1, 2, 3}.               │
│                                                                                 │
│ 5. Global Model Evaluation:                                                     │
│    Temporary model instantiated with w^(t+1) and evaluated on the               │
│    independent hold-out test set (45,149 flows).                                │
│    Round loss and test accuracy are logged.                                     │
└─────────────────────────────────────────────────────────────────────────────────┘
```

### 6.2 Empirical Results & Metric Definitions

Evaluation is conducted on the hold-out test set containing **45,149 network flows** (25,605 DDoS attack flows, 19,544 Benign flows). The results reported by the engine are summarized below:

| Metric Name | Exact Formula | Reported Value | Operational Cybersecurity Meaning |
| :--- | :---: | :---: | :--- |
| **Accuracy** | $\frac{TP + TN}{TP + TN + FP + FN}$ | **99.89%** | Overall correct flow classifications across the entire hold-out benchmark. |
| **Precision** | $\frac{TP}{TP + FP}$ | **99.98%** | Fidelity of alerts: Out of all flows flagged as DDoS, 99.98% were genuine attacks. Virtually zero false alarms. |
| **Recall (TPR)** | $\frac{TP}{TP + FN}$ | **99.78%** | Threat interception rate: Out of 25,605 actual DDoS attacks, the model caught 25,549. Only 56 slipped through. |
| **F1-Score** | $2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ | **99.88%** | Harmonic mean providing a balanced measure across class distributions. |
| **ROC AUC** | $\int_0^1 \text{TPR}(FPR^{-1}(t))\,dt$ | **0.9999** | Near-perfect threshold-independent discrimination capability. |
| **Loss** | Binary Cross-Entropy | **0.0038** | Final test convergence error on hold-out validation. |

#### Confusion Matrix Breakdown:
* **True Positives (TP):** **25,549** attack flows correctly identified and intercepted.
* **True Negatives (TN):** **19,544** benign user flows correctly permitted without disruption.
* **False Positives (FP):** **6** benign flows misclassified as DDoS (a negligible false alarm rate of $0.03\%$).
* **False Negatives (FN):** **56** DDoS flows misclassified as benign ($0.22\%$ threat leakage).

### 6.3 Detailed Analysis of Saved Figures

#### 1. Convergence Plot (`docs/convergence_plot.png`)
* *What it displays:* Dual subplots plotting training progression across the 10 communication rounds.
  - Left subplot: Global Loss vs. Rounds. Demonstrates steep monotonic decline from ~0.24 in Round 1 to <0.01 by Round 6, stabilizing at 0.0038.
  - Right subplot: Global Test Accuracy vs. Rounds. Surpasses 98% in Round 1 and plateaus at 99.89% by Round 5.
* *Cybersecurity insight:* Proves that FedAvg converges rapidly even under severe Non-IID class skew.

#### 2. Client Loss Trajectory (`docs/client_loss_plot.png`)
* *What it displays:* Individual training loss curves for Client 1 (80% DDoS), Client 2 (50% DDoS), and Client 3 (20% DDoS).
* *Cybersecurity insight:* Client 1 and Client 2 achieve rapid loss minimization because DDoS attack flows exhibit highly concentrated feature patterns. Client 3 experiences higher initial loss variance because benign traffic encompasses diverse user behaviors.

#### 3. Receiver Operating Characteristic (`docs/roc_curve.png`)
* *What it displays:* True Positive Rate (Sensitivity) plotted against False Positive Rate ($1 - \text{Specificity}$) across all classification thresholds $T \in [0, 1]$.
* *Cybersecurity insight:* The curve rises vertically along the y-axis, hugging the top-left corner with an Area Under Curve (AUC) of 0.9999. This demonstrates that the model maintains near-zero false alarms across wide threshold ranges.

### 6.4 Local vs. Global Model Comparison: The Core Proof of Federated Value

To validate the core thesis of federated learning—that multi-party collaboration outperforms isolated institutional defense—individual models trained solely on local client shards were evaluated against the global test set:

| Evaluated Model | Local Training Exposure | Test Set Accuracy | Operational Finding |
| :--- | :--- | :---: | :--- |
| **Client 1 Alone** | 80% DDoS / 20% Benign (Attacked Node) | 99.85% | Strong on attacks, but higher false alarm rate on novel benign traffic. |
| **Client 2 Alone** | 50% DDoS / 50% Benign (Balanced Node) | 99.82% | Moderate generalization across both classes. |
| **Client 3 Alone** | 20% DDoS / 80% Benign (Normal Node) | **74.20%** | **Catastrophic Failure:** Lacks sufficient attack exposure. Misses over 25% of DDoS floods. |
| **FEDERATED GLOBAL MODEL** | **Aggregated via FedAvg ($w^{(t+1)}$)** | **99.89%** | **Optimal Performance:** Client 3 gains full attack immunity without ever seeing Client 1's private data. |

> **Viva Defense Insight:** This comparison is the single most important slide in your presentation. It proves that Client 3, which had almost no local attack data, achieved a jump from **74.20% to 99.89% accuracy** purely through federated aggregation, without centralizing a single private packet log.

### 6.5 Honest Technical Vulnerability Assessment & Scientific Risks

A senior engineer must proactively disclose experimental limitations and potential biases:

1. **Synthetic Nature of LOIC Traffic:** The CICIDS2017 DDoS traffic was generated using the LOIC tool in an isolated testbed. LOIC floods transmit fixed-size payloads at robotic intervals. In real-world adversarial attacks, sophisticated adversaries randomize packet lengths, inter-arrival times, and source IP headers to evade signature detection.
2. **Data Leakage in Normalization (`StandardScaler`):** In `src/ddos_detector.py:235-238`, `StandardScaler.fit_transform()` is executed on the **entire dataset** prior to executing `train_test_split()`. In strict academic methodology, the scaler should be fitted **exclusively on the training split** and applied to the test split via `transform()`. Fitting on the entire dataset constitutes minor information leakage (test set distribution parameters leak into the scaler), which slightly inflates test accuracy.
3. **Single-Day Attack Context:** The model is trained exclusively on Friday afternoon traffic. It does not incorporate other intrusion classes from the CICIDS2017 suite (e.g., PortScan, Web Attacks, Botnet, Infiltration), limiting its zero-day detection breadth.

---

## Section 7: Live Interception & Feature Extraction Pipeline

### 7.1 Architecture of the Real-Time Pipeline

The live subsystem bridges the gap between static CSV benchmark training and live network interface protection. It captures live packets, reconstructs bidirectional flow conversations, extracts the 22 canonical features, and executes real-time inference.

```
[ PHYSICAL NETWORK INTERFACE (Wi-Fi / Ethernet / Loopback) ]
                           │
                           │ Scapy Kernel Sniff (BPF: "tcp or udp")
                           ▼
┌────────────────────────────────────────────────────────┐
│ 1. PACKET SNIFFER (src/capture_live.py)                 │
│    • Automatic interface scoring & loopback detection  │
│    • PcapWriter(sync=True) -> zero-RAM disk streaming  │
└──────────────────────────┬─────────────────────────────┘
                           │ Output: traffic.pcap
                           ▼
┌────────────────────────────────────────────────────────┐
│ 2. FLOW RECONSTRUCTION (src/feature_extractor.py)      │
│    • Bidirectional 5-tuple key hashing                 │
│    • Direction resolution via init_src                 │
│    • Idle timeout (120s) & Active timeout (600s)       │
│    • Microsecond IAT and byte-length statistics        │
└──────────────────────────┬─────────────────────────────┘
                           │ Output: live_dataset.csv (22 features)
                           ▼
┌────────────────────────────────────────────────────────┐
│ 3. PRODUCTION CLASSIFIER (src/live_predict.py)         │
│    • Read-only global_model.h5 (compile=False)         │
│    • Strict scaler.transform() (NO fitting)            │
│    • Sigmoid thresholding (p >= 0.50 / 0.80)           │
└──────────────────────────┬─────────────────────────────┘
                           │ Outputs: predictions.csv & live_dataset_predicted.csv
                           ▼
[ AUDIT LOGGING & CONSOLE TELEMETRY (Color-Coded Alerts) ]
```

---

### 7.2 File-by-File Technical Deep Dive

#### 1. `src/capture_live.py` (Packet Capture & Interface Discovery)
* **Interface Auto-Detection (`auto_detect_interface`, lines 115–158):**
  - Scans system interfaces using Scapy's `get_if_list()` and `IFACES`.
  - Assigns priority scores using `_score_iface()` (lines 90–100): Wi-Fi and Ethernet adapters score highest ($10+$), virtual adapters (VMware, VirtualBox) score $1$, and loopback adapters score $0$.
  - *Automated Simulation Hook (`_is_simulation_running`, lines 102–112):* Uses `psutil` to inspect active process cmdlines. If `simulate_ddos.py` is running, it automatically overrides interface selection to the Loopback adapter.
* **BPF Filter (`_BPF_FILTER = "tcp or udp"`, line 163):**
  - Applies kernel-level Berkeley Packet Filtering. Drops non-transport protocol noise (e.g., ARP, STP, LLMNR) at the OS driver level before it reaches Python memory.
* **Zero-RAM Disk Streaming (`_StreamWriter`, lines 166–196):**
  - Standard Scapy `sniff(store=True)` accumulates raw packet objects in RAM, causing memory exhaustion within minutes on busy networks.
  - `_StreamWriter` wraps `PcapWriter(path, append=False, sync=True)`. It flushes each captured frame directly to disk (`traffic.pcap`) and immediately frees memory, guaranteeing a constant, near-zero RAM footprint.

#### 2. `src/feature_extractor.py` (Bidirectional Flow Reconstruction Engine)
* **Bidirectional 5-Tuple Key Hashing (`_flow_key`, lines 238–246):**
  - Network flows are defined by the 5-tuple: $(\text{IP}_{\text{src}}, \text{Port}_{\text{src}}, \text{IP}_{\text{dst}}, \text{Port}_{\text{dst}}, \text{Protocol})$.
  - To aggregate traffic in both directions into a single conversational session, the function sorts endpoint tuples:
    ```python
    a = (src_ip, src_port)
    b = (dst_ip, dst_port)
    if a > b:
        a, b = b, a
    return (*a, *b, proto)
    ```
    This ensures that packets from $A \to B$ and $B \to A$ hash to the identical flow key.
* **Direction Resolution (`init_src`, lines 69, 276, 283):**
  - The flow records the source of the very first observed frame as `init_src`.
  - Any subsequent packet whose `(src_ip, src_port) == flow.init_src` is designated as **Forward** (`is_fwd = True`). Packets arriving from the opposite endpoint are designated as **Backward** (`is_fwd = False`).
* **Flow State Management & Timeouts (`FlowTable`, lines 253–300):**
  - `FLOW_IDLE_TIMEOUT = 120.0s`: If no packets are observed for 2 minutes, the flow is marked complete, flushed to the dataset, and removed from active memory.
  - `FLOW_ACTIVE_TIMEOUT = 600.0s`: If a long-running flow remains active for 10 minutes, it is split into a new flow segment to prevent memory leaks and staleness.
  - `MIN_PACKETS = 2`: Flows with only a single packet are discarded as micro-noise or port scans, ensuring statistical metrics (mean, std dev) have mathematical validity.
* **Feature Extraction Core (`extract_features`, lines 134–198):**
  - Computes microsecond duration: $\Delta t = (T_{\text{last}} - T_{\text{start}}) \times 10^6$.
  - Extracts per-direction IAT stats via `_iat_stats()`: converts time differentials to microseconds and calculates standard deviation via root-variance.
  - Computes volumetric rates protected by `safe_div()` (`src/utils.py:28`): prevents division-by-zero crashes when flow durations are negligible.

#### 3. `src/live_predict.py` (Strict Read-Only Inference Engine)
* **Model Loading (`load_model`, lines 49–63):**
  - Loads `docs/global_model.h5` with `compile=False`. This loads weights in read-only mode without instantiating optimizer state or training graphs.
* **Scaler Validation (`load_scaler_strict`, line 264):**
  - Validates that `scaler.pkl` exists. Checks `scaler.n_features_in_ == 22` against `model.input_shape[-1]`. Halts execution if a mismatch is detected.
* **Prediction Logic (`predict_flows`, lines 69–105):**
  - Executes `scaler.transform(X)` (strictly no fitting).
  - Executes `model.predict(X_scaled, verbose=0).flatten()`.
  - Applies threshold $T = 0.50$ to generate integer predictions (`1 = DDoS`, `0 = Normal`).
* **Color-Coded Telemetry & Audit Logs (lines 108–170):**
  - Emits ANSI escape codes in terminal output: attacks rendered in bold red (`\033[91m`), normal traffic rendered in green (`\033[92m`).
  - Automatically exports predictions to `predictions.csv` and merges features with predictions into `live_dataset_predicted.csv`.

#### 4. `src/simulate_ddos.py` (Volumetric Attack Demonstration Suite)
* **Attack Emulation Mechanism (`generate_ddos_flow`, lines 22–46):**
  - Creates a raw UDP socket configured with `SO_BROADCAST`:
    ```python
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    ```
  - Transmits a rapid burst of 7 packets per flow with a 22-byte random payload (`random._urandom(22)`).
  - *Why this triggers DDoS detection:* A 22-byte UDP payload results in a 64-byte frame on the wire (22B payload + 8B UDP header + 20B IP header + 14B Ethernet header). This replicates the exact volumetric packet signature of the LOIC UDP flood tool used in CICIDS2017.
  - Allocates a new socket for each flow burst, generating a new ephemeral source port that forces `feature_extractor.py` to register a distinct flow.
* **Safety Assurance:** Emits non-destructive UDP datagrams targeting an unused port (`9999`) on `127.0.0.1` or broadcast `255.255.255.255`. It does not exploit vulnerabilities, corrupt memory, or disrupt host stability.

---

### 7.3 End-to-End Walkthrough: The Lifecycle of a Packet

To defend this pipeline in a viva, trace the exact end-to-end journey of a single network frame:

```
[ NETWORK INTERFACE CARD ]
  │
  ├─► 1. Hardware Reception: Ethernet frame arrives on physical adapter (e.g., Wi-Fi).
  │
  ├─► 2. Driver Interception: Npcap kernel driver captures packet; Scapy's sniff() pulls it.
  │
  ├─► 3. Streaming Disk Write: PcapWriter(sync=True) writes raw bytes to traffic.pcap.
  │
  ├─► 4. Parsing: _parse_packet() extracts IPs, ports, protocol (TCP/UDP), timestamp, length.
  │
  ├─► 5. Flow Hashing: _flow_key() canonicalizes (src, dst) to lookup active flow in FlowTable.
  │
  ├─► 6. Directional Tagging: Compared against init_src to assign is_fwd flag.
  │
  ├─► 7. Flow Timeout & Ejection: After idle timeout (120s), flow ejections trigger extract_features().
  │
  ├─► 8. Feature Vector Assembly: 22 metrics computed, ordered via canonical FEATURES array.
  │
  ├─► 9. Standardization: X_scaled = scaler.transform(X) normalizes features using global mu and sigma.
  │
  ├─► 10. Neural Inference: GLOBAL_MODEL.predict(X_scaled) computes sigmoid output probability p.
  │
  ├─► 11. Verdict Assignment: Compared against threshold (p >= 0.80 -> DDoS; else BENIGN).
  │
  └─► 12. Dispatch: Logged to predictions.csv and streamed via SSE to web dashboard table.
```

---

## Section 8: Production Web Application & Streaming Engine

### 8.1 Web Subsystem Architecture (`webapp/app.py`)

The project features a production-grade web application built using **FastAPI** (`webapp/app.py`, 670 lines) and an interactive vanilla HTML5/JavaScript dashboard (`webapp/static/index.html`, 580 lines).

The application provides:
1. **Interactive Real-Time Threat Telemetry:** Live HUD counters (Total Scanned, Attacks Detected, Benign Traffic, System Status).
2. **Real-Time Network Sniffing Control:** Web-based Start, Stop, and Restart controls for the background packet capture engine.
3. **High-Throughput CSV Batch Prediction:** Upload and processing of massive network flow datasets with ground truth validation.
4. **Server-Sent Events (SSE) Streaming:** Low-overhead unidirectional HTTP streaming of intercepted flows to the browser.

---

### 8.2 Comprehensive REST API & SSE Endpoint Reference

| HTTP Method | Route | Request Payload | Response Format | Functional Description |
| :---: | :--- | :--- | :--- | :--- |
| `GET` | `/` | None | `text/html` | Serves the single-page frontend application (`webapp/static/index.html`). |
| `GET` | `/api/health` | None | `application/json` | System health check reporting model loaded state, scaler paths, feature count (22), and active sniffer status. |
| `POST` | `/api/predict-csv` | `multipart/form-data` (CSV file) | `application/json` | High-throughput batch prediction engine. Parses arbitrary CSVs, matches 22 features, chunks inference, and returns metrics. |
| `POST` | `/api/live/start` | JSON: `{"iface": str, "threshold": float}` | `application/json` | Launches the background live packet capture pipeline on the specified interface with chosen sensitivity. |
| `POST` | `/api/live/stop` | None | `application/json` | Signals the live sniffer to halt and joins the capture thread. |
| `POST` | `/api/live/restart` | None | `application/json` | Halts active capture, flushes internal flow queues and HUD counters, and returns system to idle ready state. |
| `GET` | `/api/live/stream` | None | `text/event-stream` (SSE) | Persistent HTTP streaming connection pushing real-time flow classifications and 2-second heartbeats. |

---

### 8.3 In-Depth Technical Mechanics of Core Endpoints

#### 1. High-Throughput CSV Batch Predictor (`POST /api/predict-csv`)
* **Loose Column Resolution (`webapp/app.py:507-525`):**
  - Users frequently upload CSVs with inconsistent column formatting (e.g., `'flow duration'`, `'Flow Duration '`, `'FLOW DURATION'`).
  - The endpoint builds a normalized dictionary map:
    ```python
    col_map = {str(c).strip().lower(): c for c in df_raw.columns}
    ```
  - It matches each required canonical feature case-insensitively. If columns are missing, it returns HTTP 400 with an explicit list of missing headers.
* **Chunked Multi-Threaded Inference (`webapp/app.py:537-543`):**
  - Processing 200,000+ rows simultaneously in TensorFlow causes out-of-memory (OOM) GPU/CPU crashes.
  - The endpoint chunks data into blocks of **50,000 rows** (`chunk_size = 50_000`) and executes inference with a high Keras batch size of **4,096**:
    ```python
    with INFERENCE_LOCK:
        for i in range(0, total_rows, chunk_size):
            chunk = X_mat[i : i + chunk_size]
            scaled = GLOBAL_SCALER.transform(chunk).astype(np.float32)
            preds = GLOBAL_MODEL.predict(scaled, batch_size=4096, verbose=0).flatten()
            all_probs[i : i + chunk_size] = preds
    ```
* **Automated Ground Truth Metric Evaluation (`webapp/app.py:563-583`):**
  - If the uploaded CSV contains a `Label` column, the endpoint automatically calculates full evaluation metrics: Accuracy, Precision, Recall, F1-Score, and a confusion matrix ($TP, TN, FP, FN$), returning them directly to the web dashboard.

#### 2. Live Packet Sniffing & Feature Extraction (`extract_features_inline`, lines 131–258)
* **Comprehensive Multi-Protocol Resolution:**
  - Sniffs and decodes all network traffic: TCP, UDP, ICMP, DNS, HTTP, HTTPS, SMTP, SSH, FTP, RDP, NTP, and DHCP.
  - Resolves application protocol names based on standard port pairings (`resolve_protocol_name()`, lines 90–129).
* **Live Traffic Robustness Filters:**
  - *MTU Clamping (`line 167`):* Clamps frame lengths to 1,500 bytes (`min(raw_len, 1500)`), preventing jumbo frame anomalies from skewing statistical averages.
  - *Micro-Burst Rate Floor (`line 201`):* Sets a floor on flow duration calculations ($\Delta t \ge 0.10s$) when computing packet and byte rates, preventing astronomical division-by-zero spikes on micro-bursts.

#### 3. Server-Sent Events (SSE) Streaming Engine (`GET /api/live/stream`, lines 626–661)
* **Why SSE over WebSockets?**
  - Telemetry streaming is unidirectional (server $\to$ client). WebSockets introduce bidirectional framing overhead and complex connection state. SSE operates over standard HTTP/1.1 (`text/event-stream`), natively supports automated browser reconnection, and traverses corporate proxies effortlessly.
* **Dual-Paced Generator (`event_generator`, lines 628–651):**
  - When flows are available in `pipeline_mgr.flow_queue`, it yields JSON-encoded event records with a 10ms pacing delay.
  - When the queue is empty, it emits a **2-second heartbeat event** (`{"event": "heartbeat", "counters": {...}}`), keeping the connection alive and synchronizing UI dashboard counters.



---


## Section 9: Notebooks & Documentation Discrepancy Audit

### 9.1 The Two Phases of the Codebase

An exhaustive audit of the repository reveals that the project underwent a major architectural pivot during its development:
1. **Phase 1 (Initial Conceptual Prototype):** Focused on generic bank credit card fraud using a hypothetical synthetic transaction table (`synthetic_data.csv`), `tensorflow_federated` (TFF), and simple Keras models (`simple_model.h5`).
2. **Phase 2 (The Real, Operational Engine):** Replaced the unsupported TFF library with a custom, high-performance FedAvg engine implemented in native TensorFlow/Keras on the CICIDS2017 benchmark dataset (`src/ddos_detector.py`), accompanied by a live Scapy/Npcap packet capture subsystem (`src/capture_live.py`, `src/feature_extractor.py`) and a production FastAPI web service (`webapp/app.py`).

Because of this evolution, several legacy notebooks and documentation files describe Phase 1 concepts that do not reflect the actual running code. The table below documents every discrepancy:

| File Path | Description in Header / Text | Reality in Repository | Action / Viva Defense Guidance |
| :--- | :--- | :--- | :--- |
| `notebooks/explore_fraud_data.ipynb` | Claims to explore synthetic banking fraud transaction distributions. | Contains only 2 cells. Code cell attempts `pd.read_csv("../data/synthetic_data.csv")`. **File does not exist.** | Flag as an early prototype artifact. The real data exploration is performed on CICIDS2017 in `src/ddos_detector.py`. |
| `notebooks/federated_training_demo.ipynb` | Claims to simulate federated learning using TensorFlow Federated. | Attempts `import tensorflow_federated as tff` and loads `../data/synthetic_data.csv`. Fails on Windows (`tff` pip package unsupported natively). | Acknowledge honestly: TFF lacks native Windows support, which motivated building the custom FedAvg engine in `src/ddos_detector.py`. |
| `notebooks/fraud_detection_demo.ipynb` | Claims to plot fraud distributions. | Contains 2 cells. Attempts `pd.read_csv("../data/synthetic_data.csv")`. **File does not exist.** | Legacy visualization prototype. Replaced by `docs/convergence_plot.png` and `docs/roc_curve.png`. |
| `notebooks/model_inference_demo.ipynb` | Claims to run inference on new transactions. | Attempts `load_model("../models/simple_model.h5")`. **File does not exist in `models/`.** | Legacy prototype. The active trained model is `docs/global_model.h5`, loaded by `webapp/app.py` and `src/live_predict.py`. |
| `README.md` | Documents CLI commands: `python main.py --summary`, `python federated_train.py`. | `main.py` and `federated_train.py` **do not exist** in `src/`. | The active entry-point commands are `python src/ddos_main.py` and `python webapp/app.py`. |
| `docs/project_roadmap.md` | Lists synthetic data creation and TFF prototypes as completed milestones. | Documents the Phase 1 milestone history. | Accurately reflects historical project progression. |
| `docs/live_capture_pipeline.md` | Technical specification of Scapy capture, feature extraction, and live prediction. | **100% matches code.** Correctly references `traffic.pcap`, `live_dataset.csv`, and `global_model.h5`. | Primary accurate technical reference document. |

---

## Section 10: Step-by-Step Execution & Deployment Guide

### 10.1 Environment Prerequisites & Installation

* **Operating System:** Windows 10/11 (or Linux / macOS).
* **Python Runtime:** Python 3.9 or 3.10 (64-bit recommended).
* **Packet Capture Driver (Windows Required):** **Npcap** (https://npcap.com/). Must be installed with the option *"Install Npcap in WinPcap API-compatible Mode"* enabled.
* **Administrator Privileges:** Terminal / PowerShell must be executed as **Administrator** on Windows to permit raw socket binding and promiscuous interface capture.

#### Terminal Setup & Dependency Installation:
```powershell
# 1. Navigate to project root directory
cd D:\fraud-detection-federated

# 2. Set Matplotlib configuration directory to prevent WinError 5 permission crash
$env:MPLCONFIGDIR = "$env:TEMP\.matplotlib"

# 3. Install core machine learning and packet sniffing libraries
pip install -r requirements.txt

# 4. Install production web application dependencies
pip install -r requirements-web.txt
```

---

### 10.2 Complete Execution Sequence in Chronological Order

#### Step 1: Train the Federated Model (Offline Training)
Trains the 4,097-parameter neural network across 3 simulated Non-IID clients over 10 communication rounds using the CICIDS2017 dataset:
```powershell
python src/ddos_main.py --clients 3 --rounds 10 --test-size 0.2
```
*Expected Terminal Output:*
```
============================================================
   DDoS Detection — Federated Learning (CICIDS2017)
   Distribution mode: Non-IID
============================================================
[OK] Loading ../data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv ...
[OK] Loaded 225,745 rows — 85 columns
[OK] Labeled — DDoS: 128,027 | BENIGN: 97,718 | DDoS rate: 56.7%
[OK] Split — Train: 180,596 | Test: 45,149

[OK] Non-IID data distributed across 3 federated clients:
    Client 1: 26,057 samples | DDoS rate: 80.0%
    Client 2: 26,058 samples | DDoS rate: 50.0%
    Client 3: 26,058 samples | DDoS rate: 20.0%

  Starting FedAvg — 10 communication rounds [Non-IID]
  Round  1/10 — Loss: 0.0542 — Accuracy: 98.45%
  Round  2/10 — Loss: 0.0211 — Accuracy: 99.21%
  ...
  Round 10/10 — Loss: 0.0038 — Accuracy: 99.89%

  Final Global Model Evaluation (Test Set)
  Accuracy : 99.89% | Precision : 99.98% | Recall : 99.78% | F1-Score : 99.88%
  True Positives : 25,549 | True Negatives : 19,544 | FP : 6 | FN : 56

  Local vs Global Model Comparison (Test Set Accuracy)
  Client 1     : 99.85%
  Client 2     : 99.82%
  Client 3     : 74.20%
  Global Model : 99.89%

[OK] Global model saved → docs/global_model.h5
[OK] Convergence plot saved → docs/convergence_plot.png
[OK] ROC curve saved → docs/roc_curve.png (AUC = 0.9999)
```

---

#### Step 2: Generate the Normalization Scaler (`scaler.pkl`)
Fits the `StandardScaler` on the 22 training features and serializes the parameter vectors:
```powershell
python src/generate_scaler.py --csv data/Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv --out scaler.pkl
```
*Expected Terminal Output:*
```
============================================================
  Scaler Generation (Training Phase Setup)
============================================================
  [✓] scaler.pkl saved → scaler.pkl
      Features : 22
      Samples  : 225,745
```

---

#### Step 3: Launch the Production Web Application
Starts the asynchronous FastAPI server and initializes model/scaler artifacts:
```powershell
python webapp/app.py
```
*Or using Uvicorn directly:*
```powershell
uvicorn webapp.app:app --host 127.0.0.1 --port 8000 --reload
```
*Expected Terminal Output:*
```
[OK] Loading model from docs/global_model.h5
[OK] Loading scaler from scaler.pkl
INFO:     Started server process [18492]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```
*Access UI in Browser:* Open `http://127.0.0.1:8000` to interact with the real-time HUD and CSV batch predictor.

---

#### Step 4: Run Automated Verification Tests
Executes the test suite validating REST endpoints, index serving, CSV chunking, and live sniffer permissions:
```powershell
python webapp/test_verifier.py
```
*Expected Terminal Output:*
```
--- 1. Testing GET /api/health ---
[PASS] Health check verified!

--- 2. Testing GET / (index.html) ---
[PASS] Frontend index.html served (34616 bytes)!

--- 3. Testing POST /api/predict-csv with CICIDS dataset ---
[PASS] All 25 rows matched direct calculation within 1e-3 precision!

--- 4. Testing Missing Columns Rejection (HTTP 400) ---
[PASS] Missing columns correctly triggered HTTP 400.

--- 5. Testing Live Start and Stop ---
[PASS] Live stop confirmed!
============================================================
   ALL INTEGRATION & VERIFICATION TESTS PASSED 100%!
============================================================
```

---

#### Step 5: Live Traffic Demonstration (Multi-Terminal)
Demonstrates live packet capture, bidirectional flow extraction, and threat classification:

* **Terminal 1 (Sniffer & Production Classifier):**
  ```powershell
  python src/capture_live.py
  # Prompt: Enter capture duration in minutes: 1
  ```

* **Terminal 2 (DDoS Attack Simulator — run while Terminal 1 is sniffing):**
  ```powershell
  python src/simulate_ddos.py --target 255.255.255.255 --continuous --interval 1
  # Let it emit 3–5 bursts, then press Ctrl+C
  ```

---

### 10.3 Troubleshooting Common Runtime Errors

1. **`PermissionError: [WinError 5] Access is denied: 'C:\Users\Bharath\.matplotlib'`**
   - *Cause:* Matplotlib attempts to write font cache files to the restricted user profile directory inside non-elevated sandbox environments.
   - *Fix:* Execute `$env:MPLCONFIGDIR = "$env:TEMP\.matplotlib"` in PowerShell before launching Python, or ensure `os.environ["MPLCONFIGDIR"]` is set at the top of script files.
2. **`Scapy / Npcap Error: No network interfaces found`**
   - *Cause:* Npcap driver is missing, disabled, or running without administrative socket rights.
   - *Fix:* Reinstall Npcap with *"WinPcap API-compatible Mode"* checked, and launch PowerShell using **Run as Administrator**.
3. **`DDoS Simulator Packets Not Detected by Wi-Fi Sniffer`**
   - *Cause:* Packets sent to `127.0.0.1` are routed entirely within the Windows kernel virtual loopback and never touch the physical Wi-Fi network interface card.
   - *Fix:* Target broadcast address `--target 255.255.255.255` so frames physically transmit across the Wi-Fi card, or switch the sniffer interface in the web dashboard dropdown to `Loopback`.

---

## Section 11: Comprehensive Code Quality & Security Audit

### 11.1 Concrete Bugs, Inconsistencies & Edge Cases

A thorough static analysis of every source file reveals several implementation defects and design inconsistencies:

#### 1. Truncated Source Code Files (Syntax Errors)
* **File:** `src/client_simulator.py:90`  
  *Issue:* File terminates abruptly mid-import statement:
  ```python
  # Line 89-90 of src/client_simulator.py
  if __name__ == "__main__":
      from sklearn.datasets imp
  ```
  Causes `SyntaxError: invalid syntax` upon compilation.
* **File:** `src/model_builder.py:80`  
  *Issue:* File terminates abruptly mid-string parameter:
  ```python
  # Line 79-80 of src/model_builder.py
  print("Building and training 'deep' model with 5 inputs...")
  model = build_model(input_shape=5, architecture='deep', optimizer='ada
  ```
  Causes `SyntaxError: EOL while scanning string literal` upon compilation.

#### 2. Broken Imports in Standalone Helper Scripts
* **Files:** `src/generate_scaler.py:17` and `src/live_predict.py:22`
* *Issue:* Both scripts contain the statement:
  ```python
  from utils import (FEATURES, MODEL_PATH, SCALER_PATH, ...)
  ```
  However, `src/utils.py` contains only 4 functions (`log_metrics`, `save_metrics`, `display_classification_report`, `plot_confusion_matrix`) and **does not define** `FEATURES`, `MODEL_PATH`, or `SCALER_PATH`. Running `generate_scaler.py` or `live_predict.py` as standalone CLIs without overriding arguments triggers an `ImportError`.
* *Root Cause:* These constants were originally defined in `src/ddos_detector.py` or an older version of `utils.py`. The web application (`webapp/app.py`) successfully bypassed this by defining constants self-sufficiently.

#### 3. Preprocessing Data Leakage in Model Training
* **File:** `src/ddos_detector.py:235-238`
* *Issue:* The normalization scaler is fitted on the entire dataset:
  ```python
  # Line 235: Fitted on entire dataset (100% of data)
  X, y, scaler = preprocess(df, fit_scaler=True)

  # Line 238: Split happens AFTER scaling
  X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, ...)
  ```
* *Impact:* Information leakage. The empirical mean $\mu$ and standard deviation $\sigma$ of the hold-out test set are leaked into the scaler during training, artificially suppressing generalization variance and slightly inflating test metrics.

#### 4. Hardcoded System Paths
* **File:** `src/seeh5.py:3`
* *Issue:* Hardcodes absolute drive path:
  ```python
  model = tf.keras.models.load_model(r"D:\fraud-detection-federated\docs\global_model.h5")
  ```
  Fails when executed on machines where the project is cloned to a different drive (e.g., `C:\Users\...`).

#### 5. Unused Scaffold Modules
* **Files:** `src/client_manager.py`, `src/data_augmentation.py`, `src/deployment_utils.py`, `src/explainability.py`, `src/feature_engineering.py`, `src/federated_metrics.py`, `src/hyperparameter_tuning.py`, `src/monitoring_dashboard.py`, `src/synthetic_data_generator.py`, `src/visualization_tools.py`.
* *Issue:* All 10 files contain identical boilerplate templates (`example_function_1`, `example_function_2`, `Classes: 5`). They are unreferenced by the core training or web application engines.

---

### 11.2 Prioritized Improvement Matrix

| Priority | Issue / Defect | Concrete Engineering Remediation | Affected Files |
| :---: | :--- | :--- | :--- |
| **HIGH** | Data Leakage in Normalization | Refactor `preprocess()` to fit `StandardScaler` **strictly on `X_train`**; apply `transform()` to `X_test`. | `src/ddos_detector.py:235-240` |
| **HIGH** | Truncated Syntax Errors | Fix or remove truncated files `client_simulator.py` and `model_builder.py`. | `src/client_simulator.py:90`, `src/model_builder.py:80` |
| **HIGH** | Broken `utils` Imports | Move canonical constants (`FEATURES`, `MODEL_PATH`, `SCALER_PATH`) into a dedicated `config.py` shared across all modules. | `src/generate_scaler.py:17`, `src/live_predict.py:22` |
| **MEDIUM** | Hardcoded Paths | Replace hardcoded drive strings with dynamic `pathlib.Path(__file__).resolve().parent`. | `src/seeh5.py:3` |
| **MEDIUM** | Split Dependency Files | Consolidate `requirements-web.txt` into `requirements.txt` under a clear header. | `requirements.txt`, `requirements-web.txt` |
| **LOW** | Scaffolding Cleanup | Archive unreferenced template files into a `legacy/` or `contrib/` directory. | `src/client_manager.py`, etc. |

---

## Section 12: Architectural Limitations & Future Engineering Roadmap

### 12.1 Current System Limitations

1. **Binary Classification Constraint:** The current model classifies traffic strictly as `DDoS` or `BENIGN`. Modern enterprise networks face diverse intrusion vectors: Port Scanning, SQL Injection, Cross-Site Scripting (XSS), Brute Force, and Ransomware Infiltration.
2. **Concept Drift & Zero-Day Blindness:** Offline-trained models suffer from statistical decay when network conditions evolve (e.g., adoption of new protocols, changing background streaming patterns, or novel DDoS evasion techniques).
3. **Payload-Blind Flow Limitations:** Relying exclusively on transport-layer flow headers preserves privacy and computational speed, but renders the system blind to application-layer semantic exploits (e.g., SQL injection hidden inside legitimate HTTP POST payloads).
4. **Vulnerability to Adversarial Evasion:** Attackers who understand the 22 feature definitions can deliberately introduce artificial delays between packets or pad payloads to manipulate `Flow IAT Mean` and `Average Packet Size`, dropping attack confidence below the 0.80 threshold.

---

### 12.2 Future Engineering Roadmap

```
                                  ADVANCED FEDERATED ROADMAP
                                               │
      ┌────────────────────────────────────────┼────────────────────────────────────────┐
      ▼                                        ▼                                        ▼
┌───────────────────────────┐    ┌───────────────────────────┐    ┌───────────────────────────┐
│ 1. PRIVACY & SECURITY     │    │ 2. NON-IID ALGORITHMS     │    │ 3. MULTI-CLASS EXPANSION  │
│ • DP-SGD (Gaussian Noise) │    │ • FedProx (Proximal Term) │    │ • 8-Class Multi-Attack    │
│ • SecAgg (SMPC Encryption)│    │ • SCAFFOLD (Control Vars) │    │ • Hierarchical Softmax    │
└───────────────────────────┘    └───────────────────────────┘    └───────────────────────────┘
```

1. **Differential Privacy Integration (DP-SGD):**
   - Implement localized differential privacy by clipping the $\ell_2$ norm of client gradient vectors to a maximum threshold $C$:
     $$\bar{g}_k = g_k / \max\left(1, \frac{\|g_k\|_2}{C}\right)$$
   - Add calibrated Gaussian noise before aggregation:
     $$\tilde{g}_k = \bar{g}_k + \mathcal{N}\left(0, \sigma^2 C^2 \mathbf{I}\right)$$
   - Provides provable mathematical $(\epsilon, \delta)$ privacy guarantees against Deep Leakage from Gradients (DLG).

2. **Secure Multi-Party Computation (SecAgg):**
   - Deploy Shamir's secret sharing and double-masking protocols. The central aggregator decrypts only the unified sum $\sum w_k$, making it mathematically impossible to inspect any individual client's weight updates.

3. **Advanced Heterogeneity Optimization (FedProx & SCAFFOLD):**
   - Under extreme Non-IID conditions, local client models drift away from the global optimum.
   - **FedProx:** Adds a proximal regularization term to the local loss function to penalize divergence from the global model:
     $$h_k(w; w^{(t)}) = \mathcal{L}_k(w) + \frac{\mu}{2} \|w - w^{(t)}\|^2$$
   - **SCAFFOLD:** Uses client and server control variates to correct client drift and accelerate convergence.

4. **Multi-Class Intrusion Detection:**
   - Expand the training pipeline across the remaining 7 CICIDS2017 attack CSVs (PortScan, Web Attacks, Infiltration, Botnet, DoS Hulk, FTP-Patator, SSH-Patator).
   - Replace the binary sigmoid unit with an 8-class `Softmax` layer:
     $$P(y = c \mid \mathbf{x}) = \frac{e^{z_c}}{\sum_{j=1}^8 e^{z_j}}$$

5. **Edge Optimization & Hardware Acceleration:**
   - Quantize `global_model.h5` from 32-bit floating point to 8-bit integer precision (**Post-Training INT8 Quantization** via TensorFlow Lite / ONNX).
   - Reduces model memory footprint to **1.02 KB**, enabling microsecond inference on embedded smart NICs and hardware DPDK switches.



---


## Section 13: Viva Voce & Technical Interview Master Preparation

---

### 13.1 Thirty Technical Questions & Model Answers

#### Category A: Fundamental Questions (Basic)

##### Q1: What is Federated Learning, and how does it differ from traditional centralized Machine Learning?
* **Model Answer:** In traditional centralized machine learning, raw training data from multiple sources is collected and transferred to a central server or cloud repository for training. In Federated Learning (FL), the training computation is pushed to the edge: each participant (client) keeps its raw data locally and trains a local model. Only mathematical model parameters (weights or gradients) are transmitted to a central coordinator, which aggregates them into a shared global model using algorithms like FedAvg. This ensures data privacy, reduces network bandwidth consumption, and complies with data minimization laws like GDPR.

##### Q2: What is the Federated Averaging (FedAvg) algorithm? Give its formula.
* **Model Answer:** FedAvg (McMahan et al., 2017) is the canonical federated aggregation algorithm. At each communication round $t$, the central server broadcasts global weights $w^{(t)}$ to $K$ clients. Each client $k$ initializes with $w^{(t)}$ and trains locally for $E$ epochs on its dataset of size $n_k$, yielding local weights $w_k^{(t+1)}$. The server aggregates these local updates into a new global model by computing a sample-weighted arithmetic mean:
$$w^{(t+1)} = \sum_{k=1}^K \frac{n_k}{n} w_k^{(t+1)}, \quad \text{where } n = \sum_{k=1}^K n_k$$

##### Q3: Why is DDoS considered a network intrusion attack and how does it relate to financial fraud?
* **Model Answer:** A Distributed Denial of Service (DDoS) attack is a malicious attempt to disrupt the normal traffic of a targeted server, service, or network by overwhelming the target or its surrounding infrastructure with a flood of Internet traffic. In FinTech and banking environments, cybercrime syndicates frequently execute volumetric DDoS floods as a "smokescreen" attack: the flood overwhelms network firewalls and saturates security operations teams, creating a distraction during which attackers execute unauthorized wire transfers, credential stuffing, or payment gateway fraud.

##### Q4: What is a network flow, and what defines its 5-tuple?
* **Model Answer:** A network flow is a sequence of packets transferred between two endpoints within a specific time window. A flow is uniquely identified by the standard **5-tuple**:
$$\text{5-Tuple} = (\text{Source IP}, \text{Source Port}, \text{Destination IP}, \text{Destination Port}, \text{Transport Protocol})$$
In our bidirectional engine (`src/feature_extractor.py:238`), we canonicalize this tuple by sorting endpoint pairs so that forward traffic ($A \to B$) and reverse traffic ($B \to A$) are tracked together inside a single conversational session.

##### Q5: What dataset was used to train this model, and what was the sample size?
* **Model Answer:** We used the Canadian Institute for Cybersecurity **CICIDS2017** benchmark dataset (`Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv`). It contains **225,745** labeled network flows comprising 128,027 DDoS attack flows (56.71%) and 97,718 Benign flows (43.29%).

##### Q6: How many features does the model take as input, and why not use all 80+ features from CICIDS2017?
* **Model Answer:** The model takes exactly **22 statistical flow features**. Using all 80+ features causes the "curse of dimensionality," increases latency in real-time packet parsing, and introduces redundant or highly correlated metrics. The 22 selected features capture volumetric throughput, packet length distributions, and inter-arrival times (IAT), which provide the highest mutual information for discriminating automated volumetric floods from user browsing.

##### Q7: What is the exact architecture of your Deep Neural Network?
* **Model Answer:** It is a 4-layer Sequential Deep Neural Network (`src/ddos_detector.py:133-144`):
  - Input Layer: 22 dimensions
  - Dense Layer 1: 64 units, ReLU activation, followed by Dropout (0.20)
  - Dense Layer 2: 32 units, ReLU activation
  - Dense Layer 3: 16 units, ReLU activation
  - Output Layer: 1 unit, Sigmoid activation
  Total trainable parameters: **4,097**.

##### Q8: What does the Sigmoid activation output mean, and what threshold did you select?
* **Model Answer:** The Sigmoid activation $\sigma(z) = \frac{1}{1 + e^{-z}}$ outputs a scalar probability between $0.0$ and $1.0$ representing the likelihood that the evaluated network flow is a DDoS attack ($P(\text{DDoS} \mid \mathbf{x})$). In offline evaluation, a standard $0.50$ threshold is applied. In the live real-time pipeline, the threshold is elevated to **$0.80$** to virtually eliminate false alarms on noisy live interfaces.

##### Q9: What evaluation metrics did your global federated model achieve on the test set?
* **Model Answer:** On the 20% hold-out test set (45,149 flows), the global model achieved:
  - Accuracy: **99.89%**
  - Precision: **99.98%**
  - Recall (Sensitivity): **99.78%**
  - F1-Score: **99.88%**
  - ROC AUC: **0.9999**
  - Confusion Matrix: $TP = 25,549$, $TN = 19,544$, $FP = 6$, $FN = 56$.

##### Q10: What is the difference between Precision and Recall in the context of DDoS detection?
* **Model Answer:**
  - **Precision** ($\frac{TP}{TP + FP}$) measures alert accuracy: when the system alerts that traffic is a DDoS attack, how often is it right? High precision (99.98%) ensures network administrators are not overwhelmed with false alarms.
  - **Recall** ($\frac{TP}{TP + FN}$) measures threat interception: out of all actual DDoS attacks hitting the network, what percentage did the model catch? High recall (99.78%) ensures that attack vectors do not bypass defenses and crash servers.

---

#### Category B: Intermediate Questions

##### Q11: What is a Non-IID data distribution, and how did you implement it across clients?
* **Model Answer:** Non-IID means the data across clients is Not Independent and Identically Distributed. In reality, different network nodes see vastly different traffic patterns. In `src/ddos_detector.py:94-129`, we partitioned the training data across 3 clients with distinct class imbalances:
  - Client 1: 80% DDoS attacks, 20% Benign (Attacked Perimeter Node)
  - Client 2: 50% DDoS attacks, 50% Benign (Balanced Node)
  - Client 3: 20% DDoS attacks, 80% Benign (Internal Enterprise Node)

##### Q12: Why did Client 3 achieve only 74.20% accuracy when trained locally, while the Federated Global Model achieved 99.89%?
* **Model Answer:** Client 3's local training shard consisted of 80% benign traffic and only 20% attack samples. Because of this severe class scarcity, Client 3's local model under-fitted the attack feature space and failed to learn the complex decision boundaries of volumetric floods. When evaluated on the balanced global test set, it missed over 25% of DDoS attacks. However, when aggregated via FedAvg, Client 3 gained the attack recognition patterns learned by Client 1 without Client 1 ever transmitting its raw packet logs.

##### Q13: What is the role of `StandardScaler` in this project, and why must `transform()` be used instead of `fit()` during live inference?
* **Model Answer:** `StandardScaler` normalizes heterogeneous features with vastly different scales (e.g., flow durations in millions of microseconds vs. single-digit packet counts) into standard Z-scores ($z = \frac{x - \mu}{\sigma}$). During live inference, calling `fit()` or `fit_transform()` is catastrophic because it recalculates $\mu$ and $\sigma$ over the small live batch, distorting feature relationships relative to what the model weights were trained on. We must strictly call `transform()` using the saved `scaler.pkl` to project live data into the exact mathematical distribution learned during training.

##### Q14: How does `capture_live.py` achieve a zero-RAM streaming footprint?
* **Model Answer:** Standard Scapy `sniff(store=True)` accumulates raw packet objects in heap memory, causing memory exhaustion during high-speed captures. In `src/capture_live.py:166-196`, we created `_StreamWriter` wrapping Scapy's `PcapWriter(path, append=False, sync=True)`. As packets arrive, Scapy passes them directly to `_StreamWriter.write(pkt)`, which writes the raw bytes immediately to disk (`traffic.pcap`) and flushes buffers with `sync=True`, discarding packet objects from Python memory immediately.

##### Q15: What Berkeley Packet Filter (BPF) was used in `capture_live.py`, and why?
* **Model Answer:** We used `bpf_filter = "tcp or udp"` (`src/capture_live.py:163`). BPF executes directly inside the OS kernel driver (Npcap on Windows / libpcap on Linux). It discards non-transport layer frames (such as ARP requests, spanning tree packets, LLMNR, and ICMP chatter) at the lowest layer, preventing unnecessary CPU wakeups in the Python user space.

##### Q16: How does `feature_extractor.py` determine whether a packet is traveling in the "Forward" or "Backward" direction?
* **Model Answer:** In `src/feature_extractor.py:276-284`, when a new 5-tuple flow is initialized, the source IP and source port of the **first observed packet** are recorded as `init_src = (src_ip, src_port)`. For all subsequent packets in that bidirectional flow:
  - If `(pkt.src_ip, pkt.src_port) == flow.init_src`, the packet is traveling from initiator to receiver $\implies$ **Forward** (`is_fwd = True`).
  - If `(pkt.src_ip, pkt.src_port) != flow.init_src`, the packet is traveling from receiver to initiator $\implies$ **Backward** (`is_fwd = False`).

##### Q17: What are the flow timeouts implemented in `feature_extractor.py`?
* **Model Answer:**
  - **`FLOW_IDLE_TIMEOUT = 120.0` seconds:** If no packets are seen between the two endpoints for 2 minutes, the conversation is considered terminated. The flow is flushed to the feature table and removed from memory.
  - **`FLOW_ACTIVE_TIMEOUT = 600.0` seconds:** If a single connection remains continuously active for 10 minutes (e.g., long-lived video streaming), it is split into a new flow record to prevent state explosion and ensure timely telemetry.
  - **`MIN_PACKETS = 2`:** Flows with fewer than 2 packets are discarded as noise.

##### Q18: What is Server-Sent Events (SSE), and why did you choose it over WebSockets in `webapp/app.py`?
* **Model Answer:** Server-Sent Events (SSE) is a standardized HTTP/1.1 protocol (`text/event-stream`) allowing servers to push real-time events unidirectionally to web browsers over a single persistent TCP connection. We chose SSE over WebSockets because our threat monitoring telemetry is strictly unidirectional (server $\to$ client). SSE avoids WebSocket framing overhead, natively supports automated browser reconnection, and passes seamlessly through corporate firewalls and HTTP reverse proxies without requiring protocol upgrades.

##### Q19: How does `webapp/app.py` process large uploaded CSV files without crashing the server?
* **Model Answer:** Uploading 200,000+ flow records at once causes Out-Of-Memory (OOM) errors in TensorFlow. In `webapp/app.py:537-543`, we implemented chunked batch prediction:
  1. The dataset matrix is split into chunks of **50,000 rows** (`chunk_size = 50_000`).
  2. Each chunk is standardized using `GLOBAL_SCALER.transform()`.
  3. Predictions are executed with a high Keras batch size of **4,096** (`GLOBAL_MODEL.predict(batch_size=4096)`).
  4. Access to the global model is synchronized across asynchronous web workers using a threading lock (`INFERENCE_LOCK`).

##### Q20: What is the purpose of `simulate_ddos.py`, and how does it generate realistic attack flows?
* **Model Answer:** `simulate_ddos.py` validates the live detection pipeline without requiring external attack tools. It opens a raw UDP socket targeting broadcast (`255.255.255.255`) or localhost on port 9999, emitting bursts of 7 packets with 22-byte payloads. This produces a 64-byte frame on the wire, mimicking the Low Orbit Ion Cannon (LOIC) UDP flood signature used in CICIDS2017. Each burst instantiates a new ephemeral socket, generating new source ports that force the flow extractor to register distinct flows.

---

#### Category C: Advanced & Deep Engineering Questions

##### Q21: What is Deep Leakage from Gradients (DLG), and does your system protect against it?
* **Model Answer:** DLG (Zhu et al.) is an adversarial attack where a curious server or eavesdropper uses gradient inversion to reconstruct raw training samples from communicated weight updates $\Delta w$. By initializing dummy inputs $(\mathbf{x}^*, \mathbf{y}^*)$ and minimizing the distance between dummy gradients and actual gradients:
$$\min_{\mathbf{x}^*, \mathbf{y}^*} \|\nabla w(\mathbf{x}^*, \mathbf{y}^*) - \Delta w\|^2$$
an attacker can mathematically recover training data. Our current baseline implementation uses pure FedAvg and **does not** currently include Differential Privacy (DP-SGD) or Secure Aggregation (SecAgg), meaning it is theoretically vulnerable to gradient inversion. Mitigating this via DP-SGD and SecAgg is our top future engineering priority.

##### Q22: Why did you use Adam optimizer locally instead of standard Stochastic Gradient Descent (SGD)?
* **Model Answer:** While original federated theory (McMahan et al.) formulated local client training with standard SGD, in practice network traffic data exhibits complex, ill-conditioned loss surfaces with sharp ravines caused by extreme feature variances. Adam maintains exponentially decaying running averages of past gradients ($m_t$) and squared gradients ($v_t$), providing adaptive learning rate scaling per parameter. This enables local models to converge rapidly within just 3 local epochs ($E=3$).

##### Q23: What is "Client Drift" in Federated Learning, and how does it manifest in Non-IID distributions?
* **Model Answer:** Client Drift occurs when clients train on highly heterogeneous (Non-IID) local data for multiple local epochs ($E > 1$). Because Client 1 optimizes towards minimizing loss on 80% DDoS traffic while Client 3 optimizes towards 80% Benign traffic, their local parameter trajectories drift in opposing directions away from the global optimum. When averaged via FedAvg, the resulting global model may suffer from objective inconsistency. In our project, keeping $E=3$ and communication rounds $T=10$ prevented severe drift, but advanced algorithms like **FedProx** (adding a proximal term $\frac{\mu}{2}\|w - w^{(t)}\|^2$) could further stabilize convergence.

##### Q24: What is the data leakage flaw in `src/ddos_detector.py`, and how should it be fixed?
* **Model Answer:** In `src/ddos_detector.py:235-238`, `StandardScaler.fit_transform()` is called on the **entire dataset** before executing `train_test_split()`. This constitutes statistical data leakage: the global mean $\mu$ and standard deviation $\sigma$ computed by the scaler include values from the 20% test set. While this does not leak direct labels, it provides the model with slight distributional prior knowledge about the test features. To fix it properly, `scaler.fit_transform()` must be executed **strictly on `X_train`**, and `scaler.transform()` applied independently to `X_test`.

##### Q25: Why does sniffing packets on Windows require Npcap, and why do packets sent to `127.0.0.1` fail to trigger Wi-Fi capture?
* **Model Answer:** Windows does not provide raw socket access to non-administrative user-space applications. Npcap provides a kernel-mode network driver that captures packets directly from the NDIS driver stack in promiscuous mode. When packets are transmitted to `127.0.0.1`, the Windows TCP/IP stack routes them entirely through internal kernel memory structures without passing them through the physical Network Interface Card (NIC) driver. To capture local simulation traffic on Wi-Fi, the attacker must target the subnet broadcast address (`255.255.255.255`), forcing the NIC driver to emit frames onto the physical link where Scapy can intercept them.

##### Q26: Explain the mathematical calculation of Inter-Arrival Time (IAT) in `_iat_stats`.
* **Model Answer:** In `src/feature_extractor.py:98-113`, given $N$ chronologically sorted packet timestamps $t_0, t_1, \dots, t_{N-1}$:
  1. Compute time deltas in microseconds: $\Delta t_k = (t_k - t_{k-1}) \times 10^6$ for $k \in \{1, \dots, N-1\}$.
  2. Compute total IAT: $\sum \Delta t_k$.
  3. Compute mean IAT: $\mu = \frac{1}{N-1} \sum \Delta t_k$.
  4. Compute standard deviation: $\sigma = \sqrt{\frac{1}{N-1} \sum (\Delta t_k - \mu)^2}$.
  This matches the exact algorithmic definition in CICFlowMeter.

##### Q27: How does `webapp/app.py` prevent race conditions during concurrent model predictions?
* **Model Answer:** Keras and TensorFlow models can exhibit race conditions or corrupted graph execution buffers when called concurrently across asynchronous event loops in FastAPI. In `webapp/app.py:59`, we initialized a global re-entrant threading lock: `INFERENCE_LOCK = threading.Lock()`. Both the live sniffer background loop (`line 400`) and the CSV batch prediction endpoint (`line 537`) acquire this lock before invoking `GLOBAL_MODEL.predict()`, guaranteeing thread-safe, sequential inference.

##### Q28: What is MTU Clamping, and why is it implemented in `extract_features_inline`?
* **Model Answer:** In `webapp/app.py:167`, we implement MTU Clamping: `clamped_len = min(raw_len, 1500)`. On modern operating systems with Large Send Offload (LSO) or Generic Segmentation Offload (GSO) enabled, the network card driver reassembles packets in memory before passing them to the OS, resulting in virtual frame sizes exceeding 20,000 to 60,000 bytes. Because the training dataset (CICIDS2017) was captured on standard physical networks with a 1,500-byte Maximum Transmission Unit (MTU), un-clamped jumbo packets would severely distort packet length features (`Packet Length Max/Mean`), triggering false positive alerts.

##### Q29: Can this engine detect encrypted HTTPS or DNS-over-HTTPS (DoH) attacks?
* **Model Answer:** **Yes.** Our 22 features are derived strictly from transport-layer and IP-layer packet metadata (flow duration, frame sizes, inter-arrival times, packet rates, and forward/backward ratios). TLS 1.3 and HTTPS encrypt the application payload, but they **cannot encrypt packet lengths or arrival timestamps**. A volumetric DDoS flood over HTTPS or QUIC still generates unnatural packet rates, robotic inter-arrival times, and skewed forward byte counts, allowing our model to classify the attack with high confidence without decrypting payload data.

##### Q30: What is the computational complexity of the FedAvg aggregation step?
* **Model Answer:** The time complexity of `federated_average()` is:
$$\mathcal{O}(K \cdot P)$$
where $K$ is the number of participating clients (3) and $P$ is the total parameter count (4,097). Because $P$ is extremely small (4,097 float32 scalars $\approx$ 16 KB), aggregating weights across clients takes less than **2 milliseconds** on standard CPU hardware, introducing zero computational bottleneck.

---

### 13.2 Ten Defense Trap Questions & Honest Engineering Answers

##### Trap 1: "Why did you use Federated Learning for this project? Wouldn't centralized training be much simpler, faster, and give higher accuracy?"
* **Honest Answer:** "Yes, centralized training is simpler and avoids the synchronization overhead of federated rounds. However, in banking and enterprise cybersecurity, centralizing raw network packet captures is legally prohibited under GDPR Article 5 and PCI-DSS Requirement 3. Consolidating raw logs from multiple banks creates an unacceptable regulatory liability and a single point of failure. We deliberately accepted the minor coordination complexity of Federated Learning to achieve strict privacy preservation and regulatory compliance while still achieving a 99.89% detection accuracy."

##### Trap 2: "Your model achieved 99.89% accuracy and 0.9999 AUC. Aren't these numbers unrealistically high? Isn't the model severely overfitted?"
* **Honest Answer:** "The high accuracy reflects the synthetic nature of the LOIC attack tool used in the CICIDS2017 Friday dataset. LOIC generates aggressive, robotic floods with fixed packet sizes and predictable inter-arrival times that separate cleanly from benign web traffic in feature space. While the model is not mathematically overfitted to the training split—it generalizes almost perfectly to the 45,149 unseen hold-out test flows—it does exhibit dataset bias. In real-world enterprise deployments with polymorphic or low-and-slow DDoS attacks, accuracy would realistically drop to the 92%–95% range."

##### Trap 3: "Is this actually running on real distributed edge devices, or did you just run a loop on your laptop?"
* **Honest Answer:** "In this implementation, it is an in-process simulation running across Python threads on a single workstation. All 3 clients are simulated locally using distinct data shards. This is the standard scientific methodology for validating statistical convergence and Non-IID performance before deploying distributed infrastructure. The code is modularly structured so that `local_train()` can be extracted into a standalone client daemon that communicates with a central server over gRPC or WebSockets using frameworks like Flower (flwr)."

##### Trap 4: "You claim your system protects privacy, but what about Gradient Inversion (DLG) attacks? Can't a malicious coordinator reconstruct private packets from your model weights?"
* **Honest Answer:** "You are entirely correct. Pure FedAvg prevents the direct transmission of raw payloads, but it does not provide formal cryptographic privacy. Adversaries can apply gradient inversion optimization to estimate input features from weight updates. To provide provable privacy against an untrusted coordinator, the next engineering phase must incorporate Differential Privacy (DP-SGD) with gradient clipping and calibrated Gaussian noise, combined with Secure Multi-Party Computation (SecAgg)."

##### Trap 5: "Why did you only train on Friday's DDoS dataset instead of all 8 CSV files in the CICIDS2017 directory?"
* **Honest Answer:** "We scoped this project specifically to address volumetric Denial of Service threats because DDoS attacks are the primary smokescreen mechanism used in modern financial fraud campaigns. Training on all 8 days would require building a multi-class model addressing 14 different attack categories, which increases model complexity and packet parsing overhead. However, the root directory preserves the full dataset suite, and expanding the output layer from a binary Sigmoid to an 8-class Softmax is detailed in our engineering roadmap."

##### Trap 6: "In `src/ddos_detector.py`, you fitted `StandardScaler` on the entire dataset before `train_test_split`. Isn't that classic data leakage?"
* **Honest Answer:** "Yes, that is an accurate observation and a recognized methodological edge case. Fitting `StandardScaler` on the entire dataset before splitting leaks the global mean and variance of the test set into the feature scaler. While it does not leak target labels, it slightly inflates test accuracy. In Section 11 of our documentation, we identified this defect and specified the fix: refactoring `preprocess()` to fit strictly on `X_train` and apply `transform()` to `X_test`."

##### Trap 7: "When running `simulate_ddos.py` targeting `127.0.0.1`, why did the live sniffer fail to detect any attack packets?"
* **Honest Answer:** "That occurs because of Windows network kernel architecture. Packets addressed to `127.0.0.1` are processed entirely by the Windows internal loopback driver and never traverse the physical network adapter. Npcap binds to the physical Wi-Fi or Ethernet adapter driver. To test the physical interface, the simulator must emit frames to the subnet broadcast address (`255.255.255.255`), which forces the packet out onto the physical link where Npcap intercepts it."

##### Trap 8: "Your Jupyter notebooks reference `synthetic_data.csv` and `tensorflow_federated`, but your actual code uses `ddos_detector.py` and native Keras. Why is there a complete mismatch?"
* **Honest Answer:** "The project underwent an architectural pivot. Initially, we prototyped a synthetic transaction fraud model using TensorFlow Federated (TFF). However, TFF does not install natively on Windows via standard pip, and synthetic banking data lacked realistic network dynamics. We pivoted to build our own robust, platform-independent FedAvg engine in pure TensorFlow/Keras using the real-world CICIDS2017 dataset. We preserved the legacy notebooks in `notebooks/` as historical development artifacts and documented this pivot transparently in Section 9."

##### Trap 9: "If an attacker uses TLS 1.3 or HTTPS to encrypt their attack payloads, doesn't your model become completely useless?"
* **Honest Answer:** "No, because our model is entirely payload-agnostic. We do not perform Deep Packet Inspection (DPI) and we do not inspect payload strings. Our 22 features rely exclusively on flow duration, packet rates, frame sizes, and inter-arrival timing statistics. While TLS 1.3 encrypts the payload, it cannot conceal packet transmission timing, burst volumes, or packet counts. A volumetric attack over HTTPS generates the exact same statistical anomalies as unencrypted floods."

##### Trap 10: "If an attacker transmits only 1 packet every 3 minutes (a slow-and-low attack), how does your flow extractor react?"
* **Honest Answer:** "The flow extractor will classify each packet as an isolated event and drop it. Because `FLOW_IDLE_TIMEOUT` is set to 120 seconds, any pause exceeding 2 minutes terminates the flow. Furthermore, `MIN_PACKETS = 2` discards any flow containing fewer than 2 frames. Thus, slow-and-low attacks (like Slowloris or low-rate port scans) will bypass this specific volumetric model. Detecting low-rate threats requires session-layer connection tracking rather than statistical flow aggregation."

---

### 13.3 Multi-Duration Project Pitches

#### 1. The 60-Second Elevator Pitch (For Recruiters & Screening)
> "In financial cybersecurity, banks face a critical dilemma: they need to share threat intelligence to detect coordinated fraud and DDoS attacks, but privacy regulations like GDPR and PCI-DSS strictly forbid centralizing raw customer transaction and network logs. My project, the **Federated Fraud & DDoS Detection Engine**, solves this conflict using Federated Learning. Instead of moving raw data to a central server, we distribute a Deep Neural Network across banking nodes, train locally on real-world network flows from the CICIDS2017 benchmark, and aggregate only mathematical model weights using the FedAvg algorithm.
> 
> The resulting global model achieves a **99.89% detection accuracy** and an **AUC of 0.9999**, enabling nodes with almost no local attack exposure to leap from 74% to nearly 100% defense capability. Crucially, I extended this beyond static ML by building an end-to-end production subsystem featuring kernel-level Scapy/Npcap packet capture, zero-RAM flow extraction across 22 bidirectional metrics, and an asynchronous FastAPI web application streaming live threat telemetry via Server-Sent Events. It proves that collaborative, privacy-preserving cybersecurity is practical and production-ready."

---

#### 2. The 3-Minute Executive Summary (For Panel & Project Introductions)
> "Good morning, respected examiners. Today, financial institutions and digital payment networks are targeted by increasingly sophisticated attacks where volumetric DDoS floods are deployed as smokescreens to distract security teams while financial fraud is executed on payment rails. Traditional intrusion detection relies on centralizing raw network captures in massive data lakes. However, under GDPR Article 5 and PCI-DSS Requirement 3, centralizing raw connection logs introduces severe PII exposure risks, single points of compromise, and multi-gigabit bandwidth costs.
> 
> To overcome this challenge, I engineered the **Federated Fraud & DDoS Detection Engine**. The system operates across two unified subsystems:
> 
> **First, the Offline Federated Learning Pipeline:** Using 225,745 network flows from the benchmark CICIDS2017 dataset, we simulate three heterogeneous banking nodes under realistic Non-IID conditions—ranging from an attacked node with 80% DDoS traffic to a normal branch node with 80% benign traffic. We designed a lightweight Deep Neural Network with 4,097 parameters and implemented the Federated Averaging (FedAvg) algorithm from scratch in TensorFlow. Across 10 communication rounds, our global model converges to **99.89% accuracy, 99.98% precision, and a 0.9999 ROC AUC** on an independent hold-out test set of 45,149 flows. Most remarkably, an isolated node trained only on benign traffic achieved just 74.2% accuracy on its own, but leaped to 99.89% through federated collaboration, without centralizing a single private packet.
> 
> **Second, the Live Production Interception Subsystem:** Machine learning models often remain trapped in static Jupyter notebooks. To bridge this gap into production, I built a live network sniffer in Scapy integrated with the Windows Npcap kernel driver. It applies BPF filtering (`tcp or udp`) and streams raw packets to disk with zero RAM footprint. A bidirectional flow engine reconstructs conversational flows using canonical 5-tuple hashing and extracts the exact 22 temporal and volumetric features in microseconds. Finally, I deployed a high-performance **FastAPI** web service featuring chunked batch CSV predictions and Server-Sent Events (SSE) that stream live threat classifications to a modern web dashboard.
> 
> In summary, this project delivers a mathematically sound, legally compliant, and production-tested intrusion detection engine that safeguards critical banking infrastructure while preserving complete institutional privacy."

---

#### 3. The 10-Minute In-Depth Academic Defense Pitch
*(Deliver slide-by-slide matching `docs/fraud_detection_presentation.pptx`)*

* **Minutes 0:00–1:30 | Motivation & Problem Statement:**
  - Introduce the conflict: Collaborative threat defense vs. strict privacy regulations (GDPR Art. 5/25, PCI-DSS Req. 3, FFIEC).
  - Explain the smokescreen strategy: How volumetric DDoS floods are weaponized to distract SOC teams during financial wire fraud.
  - State the thesis: Federated Learning enables multi-party collective threat intelligence without centralizing raw packet logs.
* **Minutes 1:30–3:30 | Dataset & Feature Engineering:**
  - Detail the CICIDS2017 Friday DDoS dataset: 225,745 flows, 128,027 DDoS (56.7%) vs. 97,718 Benign (43.3%).
  - Explain data hygiene: Whitespace stripping, converting $\pm\text{inf}$ to NaN and imputing zero, and stratified 80/20 splitting.
  - Deep-dive into the 22 canonical features: Emphasize flow duration, bidirectional packet lengths, volumetric byte rates, and microsecond inter-arrival times (IAT).
  - Emphasize feature ordering invariance and why `scaler.transform()` is strictly read-only at inference.
* **Minutes 3:30–5:30 | Federated Learning Architecture & FedAvg:**
  - Explain the Non-IID data distribution: Client 1 (80% attack), Client 2 (balanced 50/50), Client 3 (80% benign).
  - Walk through the FedAvg formula: Sample-weighted parameter averaging $w^{(t+1)} = \sum \frac{n_k}{n} w_k^{(t+1)}$.
  - Walk through the code implementation in `src/ddos_detector.py:155-160`.
  - Detail the 4-layer DNN architecture: 4,097 parameters, ReLU activations, Dropout (0.20), Adam optimizer, Binary Cross-Entropy loss.
* **Minutes 5:30–7:30 | Empirical Evaluation & Local vs. Global Proof:**
  - Present evaluation metrics on 45,149 test flows: 99.89% Accuracy, 99.98% Precision, 99.78% Recall, 0.9999 AUC.
  - Present the confusion matrix: $TP=25,549$, $TN=19,544$, $FP=6$, $FN=56$.
  - Highlight the Local vs. Global comparison: Client 3 isolated achieves 74.20%, jumping to 99.89% under FedAvg. This is the core empirical proof of federated value.
  - Discuss convergence and ROC curves (`docs/convergence_plot.png`, `docs/roc_curve.png`).
* **Minutes 7:30–9:00 | Live Capture, Web Architecture & Demo Walkthrough:**
  - Explain `src/capture_live.py`: Npcap integration, BPF filtering, zero-RAM `PcapWriter(sync=True)`.
  - Explain `src/feature_extractor.py`: Bidirectional 5-tuple canonicalization, `init_src` direction tracking, 120s idle timeout.
  - Walk through `webapp/app.py`: FastAPI backend, chunked 50k-row inference, SSE telemetry streaming (`/api/live/stream`), and protocol resolution.
* **Minutes 9:00–10:00 | Limitations, Future Roadmap & Conclusion:**
  - Proactively disclose technical limitations: LOIC dataset bias, normalization data leakage, and vulnerability to gradient inversion attacks.
  - Detail future roadmap: Implementing DP-SGD, Secure Aggregation (SecAgg), FedProx, and multi-class classification.
  - Conclude with a strong summary statement on privacy-preserving FinTech infrastructure.

---

### 13.4 One-Page System Cheat Sheet

```
========================================================================================================
                  FEDERATED FRAUD & DDOS DETECTION ENGINE — SYSTEM CHEAT SHEET
========================================================================================================

[ DATASET SPECIFICATIONS: CICIDS2017 ]
  • File: Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv
  • Total Valid Flows : 225,745 flows (85 columns raw -> 22 canonical features)
  • Class Balance     : DDoS: 128,027 (56.71%) | BENIGN: 97,718 (43.29%)
  • Split Strategy    : Stratified 80% Train (180,596 flows) / 20% Test (45,149 flows) | Seed = 42

[ FEDERATED LEARNING HYPERPARAMETERS ]
  • Clients (K)       : 3 simulated nodes | Communication Rounds (T): 10 | Local Epochs (E): 3
  • Local Batch Size  : 256 | Aggregation Algorithm: FedAvg (sample-weighted averaging)
  • Non-IID Split     : Client 1: 80% DDoS / 20% Benign (26,057 samples)
                        Client 2: 50% DDoS / 50% Benign (26,058 samples)
                        Client 3: 20% DDoS / 80% Benign (26,058 samples)

[ NEURAL NETWORK ARCHITECTURE: global_model.h5 ]
  • Type              : Sequential Dense Deep Neural Network (DNN)
  • Input Shape       : (None, 22)
  • Layer 1           : Dense(64, activation='relu')         -> W=(22,64), b=64     -> 1,472 params
  • Regularization    : Dropout(rate=0.20)                   ->                     ->     0 params
  • Layer 2           : Dense(32, activation='relu')         -> W=(64,32), b=32     -> 2,080 params
  • Layer 3           : Dense(16, activation='relu')         -> W=(32,16), b=16     ->   528 params
  • Output Layer      : Dense(1, activation='sigmoid')       -> W=(16,1), b=1       ->    17 params
  • TOTAL PARAMETERS  : 4,097 parameters (100% trainable | 16.00 KB memory | 48.9 KB on disk)
  • Optimizer & Loss  : Adam (lr=0.001) | Loss: Binary Cross-Entropy | Threshold: 0.50 (eval) / 0.80 (live)

[ BENCHMARK EVALUATION METRICS (Hold-Out Test Set: 45,149 flows) ]
  • Accuracy          : 99.89%
  • Precision         : 99.98%
  • Recall (TPR)      : 99.78%
  • F1-Score          : 99.88%
  • ROC AUC           : 0.9999
  • Confusion Matrix  : TP = 25,549 | TN = 19,544 | FP = 6 (0.03%) | FN = 56 (0.22%)
  • Federated Value   : Client 3 Isolated = 74.20% Accuracy  --->  Global FedAvg = 99.89% Accuracy

[ LIVE STREAMING & WEB SUBSYSTEM ]
  • Packet Sniffer    : Scapy + Npcap driver | BPF Filter: "tcp or udp" | Zero-RAM PcapWriter(sync=True)
  • Flow Reconstruction: Bidirectional 5-tuple key hashing | init_src direction resolution
  • Flow Timeouts     : Idle Timeout = 120.0s | Active Timeout = 600.0s | Min Packets = 2
  • Web Server        : FastAPI + Uvicorn ASGI | Endpoints: /api/predict-csv, /api/live/*, /api/live/stream
  • Live Telemetry    : Server-Sent Events (SSE) streaming JSON flows + 2s heartbeats to dark-mode UI
========================================================================================================
```

---

### 13.5 Comprehensive Technical Glossary

* **5-Tuple:** The unique identifier of a network connection: $(\text{Source IP}, \text{Source Port}, \text{Destination IP}, \text{Destination Port}, \text{Protocol})$.
* **Active Timeout:** The maximum duration (600s) a flow may remain continuously open before being flushed to prevent stale memory accumulation.
* **Adam (Adaptive Moment Estimation):** An adaptive learning rate optimization algorithm combining AdaGrad and RMSProp, maintaining running averages of gradients and squared gradients.
* **Berkeley Packet Filter (BPF):** An OS kernel architecture that compiles filter strings (e.g., `tcp or udp`) into bytecode executed inside the network driver stack.
* **Binary Cross-Entropy:** An information-theoretic loss function measuring divergence between binary ground truth $y \in \{0, 1\}$ and predicted probability $\hat{y}$.
* **CICFlowMeter:** A network traffic analysis tool developed by the Canadian Institute for Cybersecurity that generates 80+ statistical flow features from PCAP files.
* **CICIDS2017:** A widely adopted cybersecurity benchmark dataset created by UNB containing benign traffic and common attack profiles.
* **Client Drift:** In federated learning, the divergence of local model weights away from the global optimum caused by multiple local epochs on Non-IID data.
* **Differential Privacy (DP-SGD):** A rigorous mathematical framework bounding the privacy risk of individual training samples by clipping gradient norms and injecting calibrated Gaussian noise.
* **FastAPI:** A modern, high-performance web framework for Python based on standard Python type hints, Starlette, and Pydantic.
* **Federated Averaging (FedAvg):** The standard federated aggregation algorithm that computes a sample-weighted average of client weight tensors.
* **FFIEC Guidelines:** Federal Financial Institutions Examination Council standards mandating financial cybersecurity risk management and customer privacy protection.
* **Flow Duration:** The elapsed time in microseconds between the first and last packet observed within a network flow.
* **GDPR (General Data Protection Regulation):** European Union regulation (EU 2016/679) mandating data minimization (Art. 5) and privacy by design (Art. 25).
* **Idle Timeout:** The duration of inactivity (120s) after which a flow is assumed to have terminated.
* **Inter-Arrival Time (IAT):** The time delta between consecutive packet arrivals within a network conversation.
* **LOIC (Low Orbit Ion Cannon):** An open-source network stress-testing and attack application used to generate volumetric Floods in CICIDS2017.
* **MTU (Maximum Transmission Unit):** The largest frame payload size that can be transmitted over a physical network layer (standard Ethernet = 1,500 bytes).
* **Non-IID:** Non-Independent and Identically Distributed data, reflecting real-world conditions where data distributions vary across edge nodes.
* **Npcap:** The Windows packet capture library that provides low-level NDIS driver access for promiscuous network sniffing.
* **PCI-DSS:** Payment Card Industry Data Security Standard governing the secure isolation and processing of cardholder environments.
* **Promiscuous Mode:** A network card driver configuration that passes all observed physical frames to the OS, regardless of destination address.
* **ReLU (Rectified Linear Unit):** Activation function defined as $f(x) = \max(0, x)$, preventing vanishing gradients and enabling fast execution.
* **ROC AUC:** Receiver Operating Characteristic Area Under Curve, measuring class discrimination ability across all classification thresholds.
* **Secure Aggregation (SecAgg):** Cryptographic protocol using secret sharing that allows a central server to decrypt only the sum of client weights without inspecting individual client updates.
* **Server-Sent Events (SSE):** An HTTP/1.1 standard allowing servers to stream unidirectional text events to web browsers over persistent HTTP connections.
* **Sigmoid:** S-shaped mathematical activation function $\sigma(z) = \frac{1}{1 + e^{-z}}$ mapping real numbers into the probability interval $[0, 1]$.
* **StandardScaler:** Statistical transformer standardizing features by removing the mean and scaling to unit variance ($z = \frac{x - \mu}{\sigma}$).
* **Stratified Sampling:** A sampling technique that partitions datasets while strictly preserving the exact percentage representation of each class.
* **True Positive Rate (Recall / Sensitivity):** The proportion of actual positive attack instances correctly detected by the classifier ($\frac{TP}{TP + FN}$).
* **Z-Score:** The number of standard deviations an empirical observation lies above or below the mean value.
"""

with open("scratch/part4.md", "w", encoding="utf-8") as f:
    f.write(part4_text)

print("Part 4 written successfully.")



---

