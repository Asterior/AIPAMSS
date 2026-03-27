import sqlite3
import json
import pandas as pd

db = sqlite3.connect("logs.db")
rows = db.execute("""
    SELECT verdict, features FROM analysis_logs
    WHERE verdict != 'suspicious'
""").fetchall()

data = []
for verdict, features in rows:
    f = json.loads(features)
    f["label"] = 1 if verdict == "malware" else 0
    data.append(f)

df = pd.DataFrame(data)
df.to_csv("retrain_dataset.csv", index=False)

print("[INFO] Dataset prepared from execution logs")
print("[INFO] Offline retraining recommended")

