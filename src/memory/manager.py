import json
import os
import time

class MemoryManager:
    """
    Manages short-term and long-term threat memory.
    """
    def __init__(self, storage_dir="memory"):
        self.storage_dir = storage_dir
        if not os.path.exists(storage_dir):
            os.makedirs(storage_dir)

        self.short_term_memory = [] # Session-based
        self.long_term_file = os.path.join(storage_dir, "long_term.json")
        self.long_term_memory = self._load_long_term()

    def _load_long_term(self):
        if os.path.exists(self.long_term_file):
            with open(self.long_term_file, 'r') as f:
                return json.load(f)
        return {}

    def add_event(self, event):
        """
        Adds a security event to memory.
        event: { "src_ip": ..., "attack_type": ..., "risk_score": ... }
        """
        event['timestamp'] = time.time()
        self.short_term_memory.append(event)

        # If risk is high, move to long-term memory immediately
        if event.get('risk_score', 0) > 0.8:
            ip = event.get('src_ip', 'unknown')
            if ip not in self.long_term_memory:
                self.long_term_memory[ip] = []
            self.long_term_memory[ip].append(event)
            self._save_long_term()

    def _save_long_term(self):
        with open(self.long_term_file, 'w') as f:
            json.dump(self.long_term_memory, f, indent=4)

    def get_threat_history(self, ip):
        return self.long_term_memory.get(ip, [])

    def sync_global_intelligence(self):
        """
        Simulates synchronization with a global threat memory network.
        """
        print("[MEMORY] Syncing with Global Threat Memory...")
        # Placeholder for API calls
        pass
