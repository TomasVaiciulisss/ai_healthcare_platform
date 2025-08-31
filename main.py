import asyncio
from modules.patient import PatientMonitoring
from modules.diagnosis import DiagnosisEngine
from modules.alerts import EmergencyAlertSystem

async def main():
    patient = PatientMonitoring()
    diagnosis = DiagnosisEngine()
    alerts = EmergencyAlertSystem()

    await asyncio.gather(
        patient.run(),
        diagnosis.run(),
        alerts.run()
    )

if __name__ == "__main__":
    asyncio.run(main())