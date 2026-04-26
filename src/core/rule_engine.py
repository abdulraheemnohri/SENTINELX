import json
import os

class RuleEngine:
    """
    Manages and evolves firewall rules automatically.
    """
    def __init__(self, rules_file="rules.json"):
        self.rules_file = rules_file
        self.rules = self._load_rules()

    def _load_rules(self):
        if os.path.exists(self.rules_file):
            with open(self.rules_file, 'r') as f:
                return json.load(f)
        return []

    def save_rules(self):
        with open(self.rules_file, 'w') as f:
            json.dump(self.rules, f, indent=4)

    def generate_rule_from_attack(self, attack_type, target_info):
        """
        Self-evolves rules based on detected attacks.
        """
        new_rule = {
            "id": len(self.rules) + 1,
            "type": "BLOCK",
            "condition": f"attack_type == '{attack_type}'",
            "target": target_info,
            "success_count": 0,
            "age": 0
        }
        self.rules.append(new_rule)
        self.save_rules()
        print(f"[RULE ENGINE] Evolved new rule: {new_rule}")

    def prune_rules(self):
        """
        Removes weak or outdated rules.
        """
        # Simple pruning logic: remove rules with 0 success_count after some 'age'
        original_count = len(self.rules)
        self.rules = [r for r in self.rules if not (r['age'] > 10 and r['success_count'] == 0)]
        if len(self.rules) < original_count:
            print(f"[RULE ENGINE] Pruned {original_count - len(self.rules)} weak rules.")
            self.save_rules()

    def mutate_rules(self):
        """
        Randomly mutates rules to explore better defenses (Placeholder for evolution logic).
        """
        pass
