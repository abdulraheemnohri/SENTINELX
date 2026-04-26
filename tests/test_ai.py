import pytest
import numpy as np
from src.ai.anomaly import AnomalyDetector
from src.ai.classifier import AttackClassifier

def test_anomaly_detector():
    detector = AnomalyDetector()
    X_train = np.random.normal(0, 1, (20, 5))
    detector.train(X_train)
    assert detector.is_trained

    res = detector.detect(np.random.normal(0, 1, (1, 5)))
    assert "anomaly_score" in res

def test_attack_classifier():
    classifier = AttackClassifier()
    X_train = np.random.rand(10, 5)
    y_train = np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1])
    classifier.train(X_train, y_train)
    assert classifier.is_trained

    res = classifier.classify(np.random.rand(1, 5))
    assert res['attack_type'] in classifier.classes
