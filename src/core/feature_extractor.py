import numpy as np
import pandas as pd
from scapy.all import IP, TCP, UDP
import time
from collections import Counter

class FeatureExtractor:
    """
    Extracts features from network traffic for AI analysis.
    """
    def __init__(self):
        self.flow_stats = {} # (src_ip, dst_ip) -> {stats}

    def extract_from_packet(self, packet):
        """Extracts features from a single Scapy packet."""
        if not packet.haslayer(IP):
            return None

        ip_layer = packet.getlayer(IP)
        features = {
            "timestamp": time.time(),
            "src_ip": ip_layer.src,
            "dst_ip": ip_layer.dst,
            "packet_size": len(packet),
            "proto": ip_layer.proto,
            "ttl": ip_layer.ttl
        }

        if packet.haslayer(TCP):
            features["port"] = packet[TCP].dport
            features["flags"] = int(packet[TCP].flags)
        elif packet.haslayer(UDP):
            features["port"] = packet[UDP].dport
            features["flags"] = 0
        else:
            features["port"] = 0
            features["flags"] = 0

        return features

    def calculate_entropy(self, data):
        """Calculates Shannon entropy of a list of values."""
        if not data:
            return 0
        counts = Counter(data)
        probs = [count / len(data) for count in counts.values()]
        return -sum(p * np.log2(p) for p in probs)

    def process_batch(self, packets_data):
        """
        Processes a batch of packet features into a format suitable for AI models.
        packets_data: List of dicts returned by extract_from_packet
        """
        if not packets_data:
            return pd.DataFrame()

        df = pd.DataFrame(packets_data)

        # Aggregate features
        # IP Entropy
        ip_entropy = self.calculate_entropy(df['src_ip'].tolist())

        # Request Frequency (packets per second)
        duration = df['timestamp'].max() - df['timestamp'].min()
        freq = len(df) / duration if duration > 0 else 0

        # Protocol and Port variations
        proto_var = len(df['proto'].unique())
        port_var = len(df['port'].unique())

        # Mean packet size
        avg_size = df['packet_size'].mean()

        # Final AI-ready feature vector
        # [avg_packet_size, ip_entropy, frequency, proto_count, port_count, avg_duration]
        # In a real system, we'd do this per flow, but here we do it per batch for global state

        feature_vector = {
            "avg_packet_size": avg_size,
            "ip_entropy": ip_entropy,
            "request_frequency": freq,
            "protocol_variation": proto_var,
            "port_variation": port_var,
            "batch_size": len(df)
        }

        return pd.DataFrame([feature_vector])
