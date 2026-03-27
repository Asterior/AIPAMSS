import os
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# ---------------- CONFIG ----------------
DATASET_PATH = "synthetic_rf_dataset.csv"
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "rf_model.pkl")

# ---------------- LOAD DATA ----------------
if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(f"{DATASET_PATH} not found")

df = pd.read_csv(DATASET_PATH)

if "label" not in df.columns:
    raise ValueError("Dataset must contain 'label' column")

X = df.drop("label", axis=1)
y = df["label"]

# ---------------- TRAIN / TEST SPLIT ----------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ---------------- MODEL ----------------
clf = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    random_state=42,
    n_jobs=-1
)

clf.fit(X_train, y_train)

# ---------------- EVALUATION ----------------
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"RF accuracy: {acc:.4f}")

# ---------------- SAVE MODEL ----------------
os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump(clf, MODEL_PATH)

print(f"✔ Saved {MODEL_PATH}")

