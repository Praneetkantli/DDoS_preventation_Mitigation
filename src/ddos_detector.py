"""
DDoS Detection using Federated Learning on CICIDS2017 Dataset.
Simulates FedAvg across 3 client nodes to detect DDoS vs BENIGN traffic.
Run via: python ddos_main.py
"""

import os
import pickle
import pandas as pd
import numpy as np
import tensorflow as tf
import matplotlib
matplotlib.use("Agg")           # no display needed  saves to file
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_curve, auc

#  Experiment flag 
# Set True to distribute data unevenly (DDoS-heavy / balanced / BENIGN-heavy)
NON_IID = True

# Output paths
BASE_DIR         = os.path.dirname(os.path.abspath(__file__))
OUT_DIR          = os.path.abspath(os.path.join(BASE_DIR, "..", "docs"))
ROOT_DIR         = os.path.abspath(os.path.join(BASE_DIR, ".."))
CONVERGENCE_PLOT = os.path.join(OUT_DIR, "convergence_plot.png")
ROC_PLOT         = os.path.join(OUT_DIR, "roc_curve.png")
MODEL_PATH       = os.path.join(OUT_DIR, "global_model.h5")
MODEL_KERAS_PATH = os.path.join(OUT_DIR, "global_model.keras")
SCALER_PATH      = os.path.join(ROOT_DIR, "scaler.pkl")

#  Features 
FEATURES = [
    "Flow Duration", "Total Fwd Packets", "Total Backward Packets",
    "Total Length of Fwd Packets", "Total Length of Bwd Packets",
    "Fwd Packet Length Max", "Fwd Packet Length Min", "Fwd Packet Length Mean",
    "Bwd Packet Length Max", "Bwd Packet Length Min", "Bwd Packet Length Mean",
    "Flow Bytes/s", "Flow Packets/s", "Flow IAT Mean", "Flow IAT Std",
    "Fwd IAT Total", "Bwd IAT Total", "Packet Length Mean", "Packet Length Std",
    "Average Packet Size", "Avg Fwd Segment Size", "Avg Bwd Segment Size"
]

LABEL_COL  = "Label"
DDOS_LABEL = "DDoS"


#  Data Loading 002
def load_cicids2017(file_path):
    """Load CICIDS2017 CSV, strip whitespace from column names and labels."""
    print(f"[OK] Loading {file_path} ...")
    df = pd.read_csv(file_path, low_memory=False)
    df.columns = df.columns.str.strip()
    df[LABEL_COL] = df[LABEL_COL].str.strip()
    print(f"[OK] Loaded {len(df):,} rows - {df.shape[1]} columns")
    return df


#  Labelling 003
def label_ddos(df):
    """Binary label: 1 = DDoS, 0 = BENIGN. Drop any other labels."""
    df = df[df[LABEL_COL].isin([DDOS_LABEL, "BENIGN"])].copy()
    df["is_ddos"] = (df[LABEL_COL] == DDOS_LABEL).astype(int)
    ddos_n = int(df["is_ddos"].sum())
    norm_n = int((df["is_ddos"] == 0).sum())
    print(f"[OK] Labeled    DDoS: {ddos_n:,}  |  BENIGN: {norm_n:,}  "
          f"|  DDoS rate: {ddos_n / len(df) * 100:.1f}%")
    return df


#  Preprocessing 004
def preprocess(df, scaler=None, fit_scaler=True):
    """Select features, replace inf/nan, scale."""
    available = [f for f in FEATURES if f in df.columns]
    X = df[available].replace([np.inf, -np.inf], np.nan).fillna(0).values.astype(np.float32)
    y = df["is_ddos"].values.astype(np.float32)
    if fit_scaler:
        scaler = StandardScaler()
        X = scaler.fit_transform(X).astype(np.float32)
    else:
        X = scaler.transform(X).astype(np.float32)
    return X, y, scaler


#  IID Split 
def split_clients_iid(X, y, num_clients=3):
    """Split data equally across clients (IID)."""
    n, size = len(X), len(X) // num_clients
    clients = []
    for i in range(num_clients):
        start = i * size
        end = (i + 1) * size if i < num_clients - 1 else n
        clients.append((X[start:end], y[start:end]))
    return clients


#  Non-IID Split 006
def split_clients_non_iid(X, y, num_clients=3):
    """
    Non-IID distribution across num_clients clients using 100% of training data.
    Clients are assigned skewed DDoS rates ranging from DDoS-heavy to BENIGN-heavy.
    All training data is consumed across roughly equal client sizes.
    """
    ddos_idx   = np.where(y == 1)[0]
    benign_idx = np.where(y == 0)[0]
    np.random.seed(42)
    np.random.shuffle(ddos_idx)
    np.random.shuffle(benign_idx)

    n_ddos, n_benign = len(ddos_idx), len(benign_idx)

    # Assign skewed DDoS weights from heavy DDoS to heavy BENIGN
    if num_clients == 1:
        ddos_weights = np.array([1.0])
        benign_weights = np.array([1.0])
    else:
        ratios = np.linspace(0.9, 0.1, num_clients)
        ddos_weights = ratios / ratios.sum()
        benign_weights = (1.0 - ratios) / (1.0 - ratios).sum()

    ddos_counts = (ddos_weights * n_ddos).astype(int)
    benign_counts = (benign_weights * n_benign).astype(int)

    # Distribute any remainder so all samples are assigned
    ddos_counts[-1] += n_ddos - ddos_counts.sum()
    benign_counts[-1] += n_benign - benign_counts.sum()

    clients = []
    d_ptr, b_ptr = 0, 0
    for dc, bc in zip(ddos_counts, benign_counts):
        idx = np.concatenate([
            ddos_idx[d_ptr: d_ptr + dc],
            benign_idx[b_ptr: b_ptr + bc]
        ])
        np.random.shuffle(idx)
        clients.append((X[idx], y[idx]))
        d_ptr += dc
        b_ptr += bc

    return clients


#  Model 007
def build_model(input_dim, lr=0.001):
    """Build model using explicit Input() layer (avoids Keras warning)."""
    model = tf.keras.Sequential([
        tf.keras.Input(shape=(input_dim,)),          # Fix #1: explicit Input layer
        tf.keras.layers.Dense(64, activation="relu"),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dense(16, activation="relu"),
        tf.keras.layers.Dense(1, activation="sigmoid")
    ])
    model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=lr), loss="binary_crossentropy", metrics=["accuracy"])
    return model


#  FedAvg Helpers 
def summarize_weights(weights):
    """Returns a short human-readable summary of weights (L2 norm and layer means)."""
    layer_summaries = []
    total_l2 = 0.0
    for i, w in enumerate(weights):
        l2 = float(np.linalg.norm(w))
        mean = float(np.mean(w))
        total_l2 += l2 ** 2
        layer_summaries.append(f"L{i}:mean={mean:+.4f},norm={l2:.2f}")
    total_norm = np.sqrt(total_l2)
    return f"||W||={total_norm:.4f} [" + ", ".join(layer_summaries[:4]) + "...]"

# Local Training 008
def local_train(weights, X, y, epochs=3, batch_size=256, lr=0.001):
    model = build_model(X.shape[1], lr=lr)
    model.set_weights(weights)
    history = model.fit(X, y, epochs=epochs, batch_size=batch_size, verbose=0)
    train_loss = float(history.history["loss"][-1])
    train_acc = float(history.history["accuracy"][-1])
    return model.get_weights(), len(X), train_loss, train_acc

#  FedAvg Aggregation 009
def federated_average(all_weights, all_sizes):
    total = sum(all_sizes)
    return [
        sum(w * (s / total) for w, s in zip(layers, all_sizes))
        for layers in zip(*all_weights)
    ]


#  Metrics 010
def evaluate_model(model, X, y):
    loss, acc = model.evaluate(X, y, verbose=0)
    y_pred = (model.predict(X, verbose=0) > 0.5).astype(int).flatten()
    tp = int(((y_pred == 1) & (y == 1)).sum())
    tn = int(((y_pred == 0) & (y == 0)).sum())
    fp = int(((y_pred == 1) & (y == 0)).sum())
    fn = int(((y_pred == 0) & (y == 1)).sum())
    precision = tp / (tp + fp + 1e-8)
    recall    = tp / (tp + fn + 1e-8)
    f1        = 2 * precision * recall / (precision + recall + 1e-8)
    return dict(loss=loss, acc=acc, precision=precision, recall=recall,
                f1=f1, tp=tp, tn=tn, fp=fp, fn=fn)


#  Convergence Plot 011
def plot_convergence(round_losses, round_accs, save_path):
    rounds = list(range(1, len(round_losses) + 1))
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))

    ax1.plot(rounds, round_losses, "o-", color="#e74c3c", linewidth=2, label="Loss")
    ax1.set_title("Federated Training  Loss per Round", fontsize=12, fontweight="bold")
    ax1.set_xlabel("Round"); ax1.set_ylabel("Loss")
    ax1.set_xticks(rounds); ax1.grid(True, alpha=0.3); ax1.legend()

    ax2.plot(rounds, [a * 100 for a in round_accs], "o-", color="#2ecc71", linewidth=2, label="Accuracy")
    ax2.set_title("Federated Training  Accuracy per Round", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Round"); ax2.set_ylabel("Accuracy (%)")
    ax2.set_xticks(rounds); ax2.grid(True, alpha=0.3); ax2.legend()

    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
    print(f"[OK] Convergence plot saved  {save_path}")


#  ROC Curve 012
def plot_roc(model, X_test, y_test, save_path):
    y_scores = model.predict(X_test, verbose=0).flatten()
    fpr, tpr, _ = roc_curve(y_test, y_scores)
    roc_auc = auc(fpr, tpr)

    plt.figure(figsize=(7, 5))
    plt.plot(fpr, tpr, color="#3498db", lw=2,
             label=f"Global Model  (AUC = {roc_auc:.4f})")
    plt.plot([0, 1], [0, 1], color="grey", lw=1, linestyle="--", label="Random Classifier")
    plt.xlabel("False Positive Rate", fontsize=11)
    plt.ylabel("True Positive Rate", fontsize=11)
    plt.title("ROC Curve  DDoS Detection (Global Model)", fontsize=12, fontweight="bold")
    plt.legend(loc="lower right"); plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    plt.close()
    print(f"[OK] ROC curve saved  {save_path}  (AUC = {roc_auc:.4f})")
    return roc_auc


#  Main Entry  001
def run_ddos_detection(data_path, num_clients=3, num_rounds=10,
                       test_size=0.2, non_iid=NON_IID, from_scratch=False):

    load_target = MODEL_KERAS_PATH if os.path.exists(MODEL_KERAS_PATH) else (MODEL_PATH if os.path.exists(MODEL_PATH) else None)
    is_finetune = (load_target is not None) and (not from_scratch)

    print("\n" + "=" * 60)
    print("   DDoS Detection  Federated Learning (CICIDS2017)")
    mode_tag = "Non-IID" if non_iid else "IID"
    train_mode = "Fine-Tuning (Updating Global Model)" if is_finetune else "Training From Scratch"
    print(f"   Distribution mode: {mode_tag}")
    print(f"   Mode:              {train_mode}")
    print("=" * 60)

    # Load & label
    df = load_cicids2017(data_path)
    df = label_ddos(df)

    # Preprocess & Scaler management
    scaler = None
    if is_finetune and os.path.exists(SCALER_PATH):
        try:
            with open(SCALER_PATH, "rb") as f:
                scaler = pickle.load(f)
            print(f"[OK] Loaded existing scaler from {SCALER_PATH}")
            X, y, scaler = preprocess(df, scaler=scaler, fit_scaler=False)
        except Exception as e:
            print(f"[WARN] Failed to load scaler ({e}). Fitting a new scaler.")
            X, y, scaler = preprocess(df, fit_scaler=True)
    else:
        X, y, scaler = preprocess(df, fit_scaler=True)
        # Save fitted scaler
        try:
            with open(SCALER_PATH, "wb") as f:
                pickle.dump(scaler, f)
            print(f"[OK] Saved scaler to {SCALER_PATH}")
        except Exception as e:
            print(f"[WARN] Could not save scaler: {e}")

    # Train / test split (stratified) 005

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=42, stratify=y
    )
    print(f"[OK] Split    Train: {len(X_train):,}  |  Test: {len(X_test):,}")

    # Distribute across clients
    if non_iid:
        clients = split_clients_non_iid(X_train, y_train, num_clients)
        print(f"\n[OK] Non-IID data distributed across {num_clients} federated clients:")
    else:
        clients = split_clients_iid(X_train, y_train, num_clients)
        print(f"\n[OK] IID data distributed across {num_clients} federated clients:")

    for i, (cx, cy) in enumerate(clients):
        print(f"    Client {i+1}: {len(cx):,} samples | DDoS rate: {cy.mean()*100:.1f}%")

    # FedAvg training loop initialization
    lr = 0.00005 if is_finetune else 0.001
    local_epochs = 1 if is_finetune else 3

    if is_finetune:
        try:
            print(f"\n[OK] Loading existing global model from {load_target} to fine-tune...")
            global_model = tf.keras.models.load_model(load_target)
            global_weights = global_model.get_weights()
            print(f"[OK] Fine-tuning with learning rate: {lr}, local epochs per round: {local_epochs}")
        except Exception as e:
            print(f"[WARN] Failed to load {load_target} ({e}). Initializing fresh model.")
            global_model   = build_model(X_train.shape[1], lr=lr)
            global_weights = global_model.get_weights()
    else:
        global_model   = build_model(X_train.shape[1], lr=lr)
        global_weights = global_model.get_weights()

    # Baseline evaluation before starting rounds
    init_eval_m = build_model(X_test.shape[1], lr=lr)
    init_eval_m.set_weights(global_weights)
    init_loss, init_acc = init_eval_m.evaluate(X_test, y_test, verbose=0)
    print(f"\n[OK] Pre-training Baseline (Round 0)  Loss: {init_loss:.4f}  Accuracy: {init_acc*100:.2f}%")

    print(f"\n{''*60}")
    print(f"  Starting FedAvg  {num_rounds} communication rounds  [{mode_tag}]")
    print(f"{''*60}")

    round_losses, round_accs = [], []
    last_local_weights = []         # keep last round's per-client weights

    for rnd in range(1, num_rounds + 1):
        print(f"\n--- Round {rnd}/{num_rounds} ---")
        print(f"  [Global -> Clients] Broadcast Weights: {summarize_weights(global_weights)}")

        local_wts, local_sizes = [], []
        for i, (cx, cy) in enumerate(clients):
            lw, ls, c_loss, c_acc = local_train(global_weights, cx, cy, epochs=local_epochs, lr=lr)
            local_wts.append(lw)
            local_sizes.append(ls)
            print(f"  Client {i+1} ({ls:,} samples, {cy.mean()*100:.1f}% DDoS): "
                  f"Loss: {c_loss:.4f} | Acc: {c_acc*100:.2f}% | Upload Weights: {summarize_weights(lw)}")

        global_weights = federated_average(local_wts, local_sizes)
        last_local_weights = local_wts          # save for comparison

        print(f"  [FedAvg Aggregation Done] New Global Weights: {summarize_weights(global_weights)}")

        eval_m = build_model(X_test.shape[1], lr=lr)
        eval_m.set_weights(global_weights)
        loss, acc = eval_m.evaluate(X_test, y_test, verbose=0)
        round_losses.append(loss)
        round_accs.append(acc)
        print(f"  --> Global Test Evaluation: Loss: {loss:.4f} | Accuracy: {acc*100:.2f}%")

    #  Final global model 
    final_model = build_model(X_test.shape[1])
    final_model.set_weights(global_weights)
    m = evaluate_model(final_model, X_test, y_test)

    print(f"\n{''*60}")
    print("  Final Global Model Evaluation  (Test Set)")
    print(f"{''*60}")
    print(f"  Loss       : {m['loss']:.4f}")
    print(f"  Accuracy   : {m['acc']*100:.2f}%")
    print(f"  Precision  : {m['precision']*100:.2f}%")
    print(f"  Recall     : {m['recall']*100:.2f}%")
    print(f"  F1-Score   : {m['f1']*100:.2f}%")
    print(f"\n  True Positives  (DDoS caught)       : {m['tp']:,}")
    print(f"  True Negatives  (BENIGN correct)    : {m['tn']:,}")
    print(f"  False Positives (False alarms)      : {m['fp']:,}")
    print(f"  False Negatives (Missed DDoS)       : {m['fn']:,}")

    #  Local vs Global comparison 
    print(f"\n{''*60}")
    print("  Local vs Global Model Comparison  (Test Set Accuracy)")
    print(f"{''*60}")
    print(f"  {'Model':<12} {'Accuracy':>10}")
    print(f"  {''*22}")
    for i, lw in enumerate(last_local_weights):
        lm = build_model(X_test.shape[1])
        lm.set_weights(lw)
        _, local_acc = lm.evaluate(X_test, y_test, verbose=0)
        print(f"  {'Client ' + str(i+1):<12} {local_acc*100:>9.2f}%")
    print(f"  {''*22}")
    print(f"  {'Global':<12} {m['acc']*100:>9.2f}%")

    #  Save global model (native .keras and legacy .h5 for full backwards compatibility)
    os.makedirs(OUT_DIR, exist_ok=True)
    final_model.save(MODEL_KERAS_PATH)
    final_model.save(MODEL_PATH)
    print(f"\n[OK] Global model saved  {MODEL_KERAS_PATH} & {MODEL_PATH}")

    #  Convergence plot 
    plot_convergence(round_losses, round_accs, CONVERGENCE_PLOT)

    #  ROC curve + AUC 
    roc_auc = plot_roc(final_model, X_test, y_test, ROC_PLOT)

    print(f"\n  AUC Score  : {roc_auc:.4f}")
    print(f"\n{'='*60}")
    print("  DDoS Detection Complete!")
    print(f"{'='*60}\n")

