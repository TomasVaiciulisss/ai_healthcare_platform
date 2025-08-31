import asyncio
import random

class EmergencyAlertSystem:
    def __init__(self):
        self.alerts = []

    async def run(self):
        while True:
            await asyncio.sleep(5)
            if random.random() < 0.2:
                alert = "🚨 Emergency! Abnormal condition detected."
                self.alerts.append(alert)
                print(f"[ALERT] {alert}")
            else:
                print("[ALERT] All systems normal.")