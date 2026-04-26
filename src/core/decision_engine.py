class DecisionEngine:
    """
    Executes actions based on the output of the Fusion Risk Engine.
    """
    def __init__(self, mode="Learning"):
        self.mode = mode # Learning, Balanced, Strict, Autonomous

    def set_mode(self, mode):
        self.mode = mode

    def get_action(self, fusion_output):
        risk_score = fusion_output['risk_score']
        base_decision = fusion_output['decision']

        # Override behavior based on mode
        if self.mode == "Learning":
            return "LOG_ONLY"

        if self.mode == "Lockdown":
            return "BLOCK_ALL"

        if self.mode == "Strict" and risk_score > 0.4:
            return "BLOCK"

        return base_decision

    def execute_action(self, action, target_info):
        """
        Simulates enforcement of a firewall action.
        """
        print(f"[DECISION ENGINE] Mode: {self.mode} | Action: {action} on {target_info}")
        return {"status": "success", "action_taken": action}
