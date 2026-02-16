from sensors import Sensors
from edge_compute import EdgeComputeCPU, EdgeComputeGPU
from ai_model import AdaptiveAIModel
from decoy_controller import DecoyController
from decoy_units import DecoyUnits
from feedback import FeedbackSystem


def main():
    print("=== Adaptive AI Deception System Initialized ===\n")

    sensors = Sensors()
    cpu = EdgeComputeCPU()
    gpu = EdgeComputeGPU()
    ai_model = AdaptiveAIModel()
    controller = DecoyController()
    decoys = DecoyUnits()
    feedback_system = FeedbackSystem()

    sensor_data = sensors.collect_data()

    processed_data = cpu.preprocess(sensor_data)
    cpu.orchestrate()

    strategy = gpu.run_inference(ai_model, processed_data)

    command_packet = controller.execute_strategy(strategy)

    decoy_response = decoys.deploy(command_packet)

    feedback = feedback_system.collect_feedback(decoy_response)

    print("\n=== System Cycle Complete ===")
    print("Feedback Received:", feedback)


if __name__ == "__main__":
    main()
