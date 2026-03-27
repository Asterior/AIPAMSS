import numpy as np
import pandas as pd
import random

FAMILIES = ["BENIGN", "TROJAN", "RANSOMWARE", "WORM", "SPYWARE", "BOTNET", "DOWNLOADER"]

def random_behavior_sequence(family):
    base_len = random.randint(40, 120)
    seq = []

    for i in range(base_len):
        if family == "BENIGN":
            x = random.choice([1,2,3,4])
        elif family == "TROJAN":
            x = random.choice([10,11,12,13])
        elif family == "RANSOMWARE":
            x = random.choice([20,21,22,23])
        elif family == "WORM":
            x = random.choice([30,31,32,33])
        elif family == "SPYWARE":
            x = random.choice([40,41,42,43])
        elif family == "BOTNET":
            x = random.choice([50,51,52,53])
        elif family == "DOWNLOADER":
            x = random.choice([60,61,62,63])
        seq.append(x)

    return seq    

def generate():
    rf_rows = []
    lstm_seqs = []
    lstm_labels = []

    for family in FAMILIES:
        for _ in range(300):     # 7 families × 300 = 2100 samples
            # ----- RF FEATURES -----
            file_ops = random.randint(10,500)
            net_ops  = random.randint(0,100)
            syscalls = random.randint(200,4000)

            if family != "BENIGN":
                syscalls += random.randint(500,2000)
                net_ops  += random.randint(10,50)

            rf_rows.append([file_ops, net_ops, syscalls, family])

            # ----- LSTM SEQUENCE -----
            seq = random_behavior_sequence(family)
            lstm_seqs.append(seq)
            lstm_labels.append(FAMILIES.index(family))

    # ---------- Save RF dataset ----------
    df = pd.DataFrame(rf_rows, columns=["file_ops","net_ops","syscalls","label"])
    df.to_csv("synthetic_rf_dataset.csv", index=False)

    # ---------- Pad sequences for LSTM ----------
    max_len = 150
    padded = np.zeros((len(lstm_seqs), max_len))

    for i, seq in enumerate(lstm_seqs):
        length = min(len(seq), max_len)
        padded[i,:length] = seq[:length]

    np.save("synthetic_lstm_sequences.npy", padded)
    np.save("synthetic_lstm_labels.npy", np.array(lstm_labels))

    print("✔ Synthetic datasets created:" )
    print("  synthetic_rf_dataset.csv")
    print("  synthetic_lstm_sequences.npy")
    print("  synthetic_lstm_labels.npy")

if __name__ == "__main__":
    generate()
