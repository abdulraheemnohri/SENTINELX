class FusionRiskEngine:
    """
    Combines outputs from multiple AI models into a final risk score and decision.
    Formula: risk = (anomaly * 0.4) + (sequence * 0.4) + (classification * 0.2)
    """
    def __init__(self, anomaly_weight=0.4, sequence_weight=0.4, classification_weight=0.2):
        self.anomaly_weight = anomaly_weight
        self.sequence_weight = sequence_weight
        self.classification_weight = classification_weight

    def calculate_risk(self, anomaly_data, sequence_data, classification_data):
        """
        anomaly_data: {'anomaly_score': float, ...}
        sequence_data: {'risk': float, ...}
        classification_data: {'confidence': float, 'attack_type': str}
        """
        anomaly_score = anomaly_data.get('anomaly_score', 0.0)
        sequence_risk = sequence_data.get('risk', 0.0)

        # Classification impact: if confidence is high for a non-normal type, it boosts risk
        class_confidence = classification_data.get('confidence', 0.0)
        attack_type = classification_data.get('attack_type', "Normal Traffic")

        class_score = 0.0
        if attack_type != "Normal Traffic":
            class_score = class_confidence
        else:
            # If it's Normal Traffic, but confidence is low, there's some uncertainty
            class_score = 1.0 - class_confidence

        final_risk = (anomaly_score * self.anomaly_weight) +                      (sequence_risk * self.sequence_weight) +                      (class_score * self.classification_weight)

        # Decide based on risk thresholds
        decision = "ALLOW"
        if final_risk > 0.85:
            decision = "LOCKDOWN"
        elif final_risk > 0.6:
            decision = "BLOCK"
        elif final_risk > 0.3:
            decision = "LIMIT"

        return {
            "risk_score": round(final_risk, 4),
            "decision": decision,
            "attack_type": attack_type
        }
