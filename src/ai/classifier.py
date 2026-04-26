from sklearn.ensemble import RandomForestClassifier
import numpy as np

class AttackClassifier:
    """
    Identifies specific attack types using Random Forest.
    """
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.is_trained = False
        self.classes = ["Normal Traffic", "DDoS", "Port Scan", "Malware Beacon", "Data Exfiltration"]

    def train(self, X, y):
        """
        X: (samples, n_features)
        y: (samples,) - integer class labels
        """
        if len(np.unique(y)) < 2:
            return
        self.model.fit(X, y)
        self.is_trained = True

    def classify(self, X):
        """
        X: (1, n_features)
        Returns: { "attack_type": "string", "confidence": float }
        """
        if not self.is_trained:
            return {"attack_type": "Normal Traffic", "confidence": 1.0}

        probs = self.model.predict_proba(X)[0]
        max_idx = np.argmax(probs)

        return {
            "attack_type": self.classes[max_idx],
            "confidence": float(probs[max_idx])
        }
