import asyncio
import random

class DiagnosisEngine:
    def __init__(self):
        self.predictions = []

    async def run(self):
        while True:
            await asyncio.sleep(4)
            condition = random.choice(["Healthy", "Risk of Hypertension", "Arrhythmia Detected"])
            self.predictions.append(condition)
            print(f"[Diagnosis] Prediction: {condition}")