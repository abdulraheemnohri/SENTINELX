import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

class SequenceModel:
    """
    Detects time-based attack patterns using LSTM.
    """
    def __init__(self, input_dim=5, sequence_length=10):
        self.input_dim = input_dim
        self.sequence_length = sequence_length
        self.model = self._build_model()
        self.is_trained = False

    def _build_model(self):
        model = Sequential([
            LSTM(32, input_shape=(self.sequence_length, self.input_dim)),
            Dense(16, activation='relu'),
            Dense(1, activation='sigmoid')
        ])
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        return model

    def train(self, X, y, epochs=5):
        """
        X: (samples, sequence_length, input_dim)
        y: (samples, 1) - 1 for attack pattern, 0 for normal
        """
        if len(X) < 5:
            return
        self.model.fit(X, y, epochs=epochs, verbose=0)
        self.is_trained = True

    def predict(self, sequence):
        """
        sequence: (1, sequence_length, input_dim)
        Returns: { "pattern": "string", "risk": float }
        """
        if not self.is_trained:
            return {"pattern": "unknown", "risk": 0.0}

        risk = float(self.model.predict(sequence)[0][0])

        # Heuristic labels based on risk
        pattern = "normal"
        if risk > 0.8:
            pattern = "slow_scan_or_botnet"
        elif risk > 0.5:
            pattern = "suspicious_sequence"

        return {
            "pattern": pattern,
            "risk": risk
        }
