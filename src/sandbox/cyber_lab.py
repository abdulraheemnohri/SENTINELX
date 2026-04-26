import random
import time
from scapy.all import IP, TCP, UDP, Ether

class CyberLab:
    """
    Simulation sandbox for testing attacks in a safe environment.
    """
    def __init__(self):
        self.attack_types = ["DDoS", "Port Scan", "Malware Beacon"]

    def simulate_ddos(self, target_ip="192.168.1.100", num_packets=100):
        """Generates simulated DDoS traffic."""
        packets = []
        for _ in range(num_packets):
            src_ip = f"10.0.0.{random.randint(1, 254)}"
            # Small packets, high frequency
            pkt = IP(src=src_ip, dst=target_ip)/TCP(dport=80, flags="S")
            packets.append(pkt)
        return packets

    def simulate_port_scan(self, target_ip="192.168.1.100", start_port=1, end_port=100):
        """Generates simulated Port Scan traffic."""
        packets = []
        src_ip = "172.16.0.5"
        for port in range(start_port, end_port + 1):
            pkt = IP(src=src_ip, dst=target_ip)/TCP(dport=port, flags="S")
            packets.append(pkt)
        return packets

    def simulate_normal_traffic(self, num_packets=50):
        """Generates simulated normal web traffic."""
        packets = []
        for _ in range(num_packets):
            src_ip = "192.168.1.5"
            dst_ip = "8.8.8.8"
            # Larger packets, varied ports
            pkt = IP(src=src_ip, dst=dst_ip)/TCP(sport=random.randint(1024, 65535), dport=443, flags="PA")
            packets.append(pkt)
        return packets

    def run_simulation(self, attack_type):
        """Executes a simulation and returns packet list."""
        print(f"[CYBER LAB] Running simulation: {attack_type}")
        if attack_type == "DDoS":
            return self.simulate_ddos()
        elif attack_type == "Port Scan":
            return self.simulate_port_scan()
        else:
            return self.simulate_normal_traffic()
