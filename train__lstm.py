import os
import json
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense
from tensorflow.keras.preprocessing.sequence import pad_sequences
from sklearn.model_selection import train_test_split

DATASET_DIR = "dataset"
MAX_LEN = 200

# Build syscall map
syscalls = set()
for label in ["malware", "benign"]:
    for f in os.listdir(f"{DATASET_DIR}/{label}"):
        with open(f"{DATASET_DIR}/{label}/{f}") as fh:
            for line in fh:
                if "(" in line:
                    syscalls.add(line.split("(")[0].strip())

syscall_map = {s:i+1 for i,s in enumerate(syscalls)}
with open("models/syscall_map.json", "w") as f:
    json.dump(syscall_map, f)

def encode_file(path):
    seq = []
    with open(path) as f:
        for line in f:
            if "(" in line:
                name = line.split("(")[0].strip()
                if name in syscall_map:
                    seq.append(syscall_map[name])
    return seq

X, y = [], []

for label, cls in [("benign", 0), ("malware", 1)]:
    for f in os.listdir(f"{DATASET_DIR}/{label}"):
        X.append(encode_file(f"{DATASET_DIR}/{label}/{f}"))
        y.append(cls)

X = pad_sequences(X, maxlen=MAX_LEN)
y = np.array(y)

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.2, stratify=y
)

model = Sequential([
    Embedding(len(syscall_map)+1, 64),
    LSTM(64),
    Dense(1, activation="sigmoid")
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)

model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=5,
    batch_size=32
)

model.save("models/lstm_model.h5")
print("✔ LSTM model trained & saved")
