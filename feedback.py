class FeedbackSystem:
    def collect_feedback(self, decoy_response):
        print("[FEEDBACK LOOP] Collecting real-time feedback...")
        return {
            "enemy_reaction": decoy_response["enemy_reaction"]
        }
