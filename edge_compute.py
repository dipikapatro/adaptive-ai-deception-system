class EdgeComputeCPU:
    def preprocess(self, sensor_data):
        print("[CPU - AMD Ryzen 7 7840U] Preprocessing data...")
        processed = {k: v * 0.9 for k, v in sensor_data.items()}
        return processed

    def orchestrate(self):
        print("[CPU] System orchestration running...")


class EdgeComputeGPU:
    def run_inference(self, model, processed_data):
        print("[GPU - AMD Radeon RX 7700 XT] Running AI inference...")
        return model.predict(processed_data)
