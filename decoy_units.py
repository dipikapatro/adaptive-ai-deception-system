class DecoyUnits:
    def deploy(self, command_packet):
        print("[DECOY UNITS] Deploying:", command_packet["command"])
        response = {
            "deployment_status": "Successful",
            "enemy_reaction": "Enemy tracking decoy"
        }
        return response
