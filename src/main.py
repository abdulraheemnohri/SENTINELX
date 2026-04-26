import time
import numpy as np
from src.core.feature_extractor import FeatureExtractor
from src.ai.anomaly import AnomalyDetector
from src.ai.sequence import SequenceModel
from src.ai.classifier import AttackClassifier
from src.ai.fusion import FusionRiskEngine
from src.core.decision_engine import DecisionEngine
from src.core.rule_engine import RuleEngine
from src.memory.manager import MemoryManager
from src.sandbox.cyber_lab import CyberLab

class SentinelX:
    def __init__(self):
        print("🛡️ Initializing SENTINELX – Autonomous Self-Learning Firewall")
        self.extractor = FeatureExtractor()
        self.anomaly_detector = AnomalyDetector()
        self.sequence_model = SequenceModel(input_dim=5, sequence_length=5)
        self.classifier = AttackClassifier()
        self.fusion_engine = FusionRiskEngine()
        self.decision_engine = DecisionEngine(mode="Balanced")
        self.rule_engine = RuleEngine()
        self.memory = MemoryManager()
        self.sandbox = CyberLab()

        self.is_running = True

    def train_baseline(self):
        print("[SENTINELX] Training AI models with baseline traffic...")
        # Simulate normal traffic for training
        packets = self.sandbox.simulate_normal_traffic(num_packets=100)
        packet_features = [self.extractor.extract_from_packet(p) for p in packets]
        batch_df = self.extractor.process_batch(packet_features)

        # Prepare training data
        X = batch_df.drop(columns=['batch_size']).values
        X_repeated = np.repeat(X, 10, axis=0) # Fake some data volume

        self.anomaly_detector.train(X_repeated)

        # Sequence training
        X_seq = np.random.rand(10, 5, 5) # Dummy seq data
        y_seq = np.zeros((10, 1))
        self.sequence_model.train(X_seq, y_seq)

        # Classifier training
        y_class = np.zeros(10)
        self.classifier.train(X_repeated, y_class)

        print("[SENTINELX] AI Models ready.")

    def run_cycle(self, simulation_type=None):
        """A single detection/action cycle."""
        if simulation_type:
            packets = self.sandbox.run_simulation(simulation_type)
        else:
            packets = self.sandbox.simulate_normal_traffic(num_packets=10)

        packet_features = [self.extractor.extract_from_packet(p) for p in packets]
        batch_df = self.extractor.process_batch(packet_features)

        if batch_df.empty:
            return

        X = batch_df.drop(columns=['batch_size']).values

        # 1. AI Analysis
        anomaly_res = self.anomaly_detector.detect(X)

        # Dummy sequence input for now
        seq_input = np.random.rand(1, 5, 5)
        sequence_res = self.sequence_model.predict(seq_input)

        classifier_res = self.classifier.classify(X)

        # 2. Fusion & Risk
        fusion_out = self.fusion_engine.calculate_risk(anomaly_res, sequence_res, classifier_res)

        # 3. Decision
        action = self.decision_engine.get_action(fusion_out)

        # 4. Memory & Rule Evolution
        self.memory.add_event({
            "src_ip": packet_features[0]['src_ip'],
            "attack_type": fusion_out['attack_type'],
            "risk_score": fusion_out['risk_score'],
            "action": action
        })

        if action in ["BLOCK", "LOCKDOWN"]:
            self.rule_engine.generate_rule_from_attack(fusion_out['attack_type'], packet_features[0]['src_ip'])

        # 5. Output
        print(f"--- Cycle Result ---")
        print(f"Detected: {fusion_out['attack_type']} | Risk: {fusion_out['risk_score']}")
        print(f"Action: {action}")
        print(f"--------------------")

if __name__ == "__main__":
    sentinel = SentinelX()
    sentinel.train_baseline()

    print("\n[SENTINELX] Starting monitoring loop...")
    # Run a few simulated cycles
    sentinel.run_cycle("Normal")
    sentinel.run_cycle("Port Scan")
    sentinel.run_cycle("DDoS")
