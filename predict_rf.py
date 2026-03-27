import joblib
import os

MODEL_PATH = "models/rf_model.pkl"

def predict_rf(features: dict):
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("RF model not found")

    model = joblib.load(MODEL_PATH)

    # ✅ MUST MATCH TRAINING FEATURES (3 ONLY)
    X = [[
        features["syscall_count"],
        features["file_modifications"],
        features["net_packets"]
    ]]

    prob = model.predict_proba(X)[0]
    score = float(max(prob))
    label = "malware" if model.predict(X)[0] == 1 else "benign"

    return label, score

