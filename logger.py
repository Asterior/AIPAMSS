import sqlite3
import json
import time

def log_result(filename, file_hash, verdict, confidence, features):
    db = sqlite3.connect("logs.db")
    ts = time.strftime("%Y-%m-%d %H:%M:%S")

    db.execute("""
        INSERT INTO analysis_logs
        (filename, verdict, confidence, file_hash, features, timestamp)
        VALUES (?,?,?,?,?,?)
    """, (
        filename,
        verdict,
        confidence,
        file_hash,
        json.dumps(features),
        ts
    ))

    db.commit()
    db.close()

