import asyncio
import random

class PatientMonitoring:
    def __init__(self):
        self.heart_rate = 70
        self.blood_pressure = (120, 80)

    async def run(self):
        while True:
            await asyncio.sleep(2)
            self.heart_rate = random.randint(60, 120)
            self.blood_pressure = (random.randint(100, 140), random.randint(70, 90))
            print(f"[Patient] HR: {self.heart_rate} BPM, BP: {self.blood_pressure}")