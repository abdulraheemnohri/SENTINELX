from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyDetector:
    """
    Detects unusual network behavior using Isolation Forest.
    """
    def __init__(self, contamination=0.1):
        self.model = IsolationForest(contamination=contamination, random_state=42)
        self.is_trained = False

    def train(self, X):
        """
        Trains the Isolation Forest model.
        X: array-like of shape (n_samples, n_features)
        """
        if len(X) < 10: # Minimum samples to train
            return
        self.model.fit(X)
        self.is_trained = True

    def detect(self, X):
        """
        Calculates anomaly scores.
        Returns: { "anomaly_score": float, "status": "suspicious" | "normal" }
        """
        if not self.is_trained:
            return {"anomaly_score": 0.0, "status": "learning"}

        # decision_function returns the average anomaly score of base classifiers.
        # The lower, the more abnormal.
        raw_score = self.model.decision_function(X)[0]

        # Normalize score to 0-1 (1 being highly anomalous)
        # IsolationForest decision_function is usually in range [-0.5, 0.5]
        # Map roughly: 0.5 -> 0, -0.5 -> 1
        norm_score = max(0, min(1, (0.5 - raw_score)))

        status = "suspicious" if norm_score > 0.7 else "normal"

        return {
            "anomaly_score": float(norm_score),
            "status": status
        }
