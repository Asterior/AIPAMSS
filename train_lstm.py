import numpy as np
import tensorflow as tf
from tensorflow.keras import layers, models

X = np.load("synthetic_lstm_sequences.npy")
y = np.load("synthetic_lstm_labels.npy")

model = models.Sequential([
    layers.Input(shape=(40, 1)),
    layers.LSTM(64, return_sequences=False),
    layers.Dense(32, activation="relu"),
    layers.Dense(1, activation="sigmoid")
])

model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

history = model.fit(X, y, epochs=5, batch_size=16, validation_split=0.2)

model.save("lstm_model.h5")
print("✔ Saved lstm_model.h5")
