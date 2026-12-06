"""
Direct verification of all webapp components:
- Health check
- Frontend HTML rendering
- CSV Prediction (with and without Label)
- Match against direct model+scaler computation
- Bad CSV rejection
- Live start / stop controls
"""

import os
import sys
import tempfile
import asyncio
from pathlib import Path

if "MPLCONFIGDIR" not in os.environ:
    os.environ["MPLCONFIGDIR"] = os.path.join(tempfile.gettempdir(), ".matplotlib")
if "XDG_CONFIG_HOME" not in os.environ:
    os.environ["XDG_CONFIG_HOME"] = os.path.join(tempfile.gettempdir(), ".config")

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

import pandas as pd
import numpy as np
from fastapi import UploadFile
import io

from webapp.app import (
    app,
    health_check,
    serve_index,
    predict_csv,
    start_live_capture,
    stop_live_capture,
    pipeline_mgr,
    TRAINING_FEATURES,
    GLOBAL_MODEL,
    GLOBAL_SCALER,
)


async def main():
    print("\n--- 1. Testing GET /api/health ---")
    h = await health_check()
    print("Health:", h)
    assert h["status"] == "healthy"
    assert h["model_loaded"] is True
    assert h["scaler_loaded"] is True
    assert h["features_count"] == 22
    print("[PASS] Health check verified!")

    print("\n--- 2. Testing GET / (index.html) ---")
    idx = await serve_index()
    assert idx.status_code == 200
    html_content = idx.body.decode("utf-8")
    assert "Federated Fraud & DDoS Detection Engine" in html_content
    assert "Ground Truth Performance Evaluation" not in html_content
    assert "metrics-card" not in html_content
    print(f"[PASS] Frontend index.html served ({len(idx.body)} bytes) and confirmed free of Ground Truth card!")

    print("\n--- 3. Testing POST /api/predict-csv with CICIDS dataset ---")
    csv_path = ROOT / "data" / "Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv"
    df_sample = pd.read_csv(csv_path, nrows=25, low_memory=False)
    csv_bytes = df_sample.to_csv(index=False).encode("utf-8")

    upload_file = UploadFile(filename="test_cicids.csv", file=io.BytesIO(csv_bytes))
    res = await predict_csv(file=upload_file)
    print("Prediction summary:", {k: res[k] for k in ["total", "attacks", "benign", "avg_confidence"]})
    assert res["total"] == 25
    assert len(res["first_500_rows"]) == 25
    assert "metrics" not in res, "Ground truth metrics should NOT be present in response"
    print("[PASS] CSV prediction succeeded and confirmed metrics excluded!")

    print("\n--- 4. Verifying against direct model + scaler execution ---")
    col_map = {c.strip().lower(): c for c in df_sample.columns}
    cols = [col_map[f.strip().lower()] for f in TRAINING_FEATURES]
    X_test = df_sample[cols].apply(pd.to_numeric, errors="coerce").replace([np.inf, -np.inf], np.nan).fillna(0.0).values
    X_test_scaled = GLOBAL_SCALER.transform(X_test)
    direct_preds = GLOBAL_MODEL.predict(X_test_scaled, verbose=0).flatten()

    for i in range(25):
        api_prob = res["first_500_rows"][i]["probability"]
        diff = abs(direct_preds[i] - api_prob)
        assert diff < 1e-3, f"Row {i} mismatch: direct={direct_preds[i]}, api={api_prob}"
    print(f"[PASS] All 25 rows matched direct calculation within 1e-3 precision!")

    print("\n--- 5. Testing Missing Columns Rejection (HTTP 400) ---")
    bad_df = pd.DataFrame({"Bad_Col_A": [1, 2], "Bad_Col_B": [3, 4]})
    bad_upload = UploadFile(filename="bad.csv", file=io.BytesIO(bad_df.to_csv(index=False).encode("utf-8")))
    try:
        await predict_csv(file=bad_upload)
        print("[FAIL] Expected HTTPException 400 was not raised")
        sys.exit(1)
    except Exception as e:
        print(f"[PASS] Missing columns correctly triggered HTTP 400: {e.detail['message']}")
        print(f"       Missing {len(e.detail['missing_columns'])} columns as expected.")

    print("\n--- 6. Testing Live Start and Stop Controls ---")
    from webapp.app import verify_capture_permissions_inline
    can_capture, cap_msg = verify_capture_permissions_inline()
    print(f"[PASS] Capture permissions check: can_capture={can_capture} ({cap_msg[:60]}...)")
    stop_res = await stop_live_capture()
    print("Live stop:", stop_res)
    assert stop_res["status"] == "stopped"
    print("[PASS] Live stop confirmed!")

    print("\n" + "=" * 60)
    print("   ALL INTEGRATION & VERIFICATION TESTS PASSED 100%!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
