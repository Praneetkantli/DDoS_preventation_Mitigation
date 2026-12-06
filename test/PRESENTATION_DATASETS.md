# Presentation & Demo Datasets Guide

These datasets are located in `D:\fraud-detection-federated\test\` and are specifically prepared for live demonstrations, examiner vivas, and project presentations.

### Key Characteristics
- **Unlabelled**: No `Label` or `is_ddos` columns. Represents genuine raw production network flow captures.
- **22 Flow Features**: Matches the exact feature set required by the model and scaler.
- **Compact & Fast**: Sized between 1,000 and 5,000 rows (127 KB to 646 KB), allowing instantaneous upload and live inference in the web application.

---

### Dataset Summary & Presentation Scenarios

| Dataset File | Rows | File Size | Scenario / Purpose | Expected Model Output |
| :--- | :---: | :---: | :--- | :--- |
| **`presentation_quick_demo_1000.csv`** | 1,000 | 127 KB | **Quick 2-Second Demo**: Fast live upload showing occasional anomalies. | **10% DDoS** (100 flows), **90% BENIGN** (900 flows) |
| **`presentation_benign_traffic.csv`** | 2,500 | 314 KB | **Clean Enterprise Traffic**: Demonstrates zero false alarms on normal traffic. | **0.08% DDoS** (2 flows), **99.92% BENIGN** (2,498 flows) |
| **`presentation_ddos_attack.csv`** | 2,500 | 355 KB | **Volumetric DDoS Attack**: Demonstrates high sensitivity and detection accuracy. | **99.8% DDoS** (2,495 flows), **0.2% BENIGN** (5 flows) |
| **`presentation_mixed_traffic.csv`** | 5,000 | 646 KB | **Enterprise Under Attack**: 75% benign background traffic + 25% attack burst. | **25.04% DDoS** (1,252 flows), **74.96% BENIGN** (3,748 flows) |
| **`presentation_balanced_evaluation.csv`** | 3,000 | 401 KB | **50/50 Balanced Benchmark**: Equal distribution of normal and attack traffic. | **49.9% DDoS** (1,497 flows), **50.1% BENIGN** (1,503 flows) |

---

### How to Use During Presentation

1. Open the web dashboard: `http://localhost:8000`
2. Navigate to the **"Batch CSV Analysis"** tab.
3. Drag & drop or browse to `D:\fraud-detection-federated\test\` and select any of the above files.
4. Click **"Run Model Inference"**.
5. Explain to the examiners:
   - *"The uploaded dataset contains raw, unlabelled network flow features extracted from real traffic."*
   - *"Our federated Dense neural network processes the 22 features, normalizes them via the fitted StandardScaler, and renders individual flow verdicts and overall attack ratios."*
