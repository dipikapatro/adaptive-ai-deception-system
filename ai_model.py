class AdaptiveAIModel:
    def predict(self, processed_data):
        print("[AI MODEL] Generating adaptive decoy strategy...")

        threat_level = (
            processed_data["radar_signal_strength"] +
            processed_data["enemy_velocity"]
        ) / processed_data["enemy_distance"]

        if threat_level > 0.5:
            strategy = "Deploy Fast Moving Decoys"
        else:
            strategy = "Deploy Static Radar Decoys"

        return strategy
