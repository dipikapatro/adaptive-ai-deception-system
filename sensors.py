import random

class Sensors:
    def collect_data(self):
        data = {
            "radar_signal_strength": random.randint(50, 100),
            "enemy_distance": random.randint(100, 1000),
            "enemy_velocity": random.randint(10, 50)
        }
        print("[SENSORS] Data Collected:", data)
        return data
