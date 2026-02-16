class DecoyController:
    def execute_strategy(self, strategy):
        print("[DECOY CONTROLLER] Executing strategy:", strategy)
        return {
            "command": strategy,
            "status": "Commands Sent to Decoy Units"
        }
