import pytest
import numpy as np
from src.core.feature_extractor import FeatureExtractor
from src.ai.fusion import FusionRiskEngine

def test_feature_extractor():
    extractor = FeatureExtractor()
    assert extractor.calculate_entropy([1, 1, 1]) == 0
    assert extractor.calculate_entropy([1, 2]) == 1.0

def test_fusion_engine():
    engine = FusionRiskEngine(anomaly_weight=0.5, sequence_weight=0.5, classification_weight=0.0)
    res = engine.calculate_risk({'anomaly_score': 1.0}, {'risk': 1.0}, {})
    assert res['risk_score'] == 1.0
    assert res['decision'] == "LOCKDOWN"

    res_low = engine.calculate_risk({'anomaly_score': 0.1}, {'risk': 0.1}, {})
    assert res_low['risk_score'] == 0.1
    assert res_low['decision'] == "ALLOW"
