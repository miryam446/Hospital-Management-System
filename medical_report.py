# ============================================================
# Module: medical_report.py
# Description: Handles creation and retrieval of medical
#              reports linked to patients and doctors
# ============================================================

from modules.patient import get_patient_by_id
from modules.doctor import get_doctor_by_id

# In-memory storage for medical reports
reports = []
report_id_counter = 1


def add_report(patient_id, doctor_id, diagnosis, prescription, notes=""):
    """
    Create a new medical report for a patient.
    Parameters:
        patient_id    (int): ID of the patient
        doctor_id     (int): ID of the doctor writing the report
        diagnosis     (str): Medical diagnosis
        prescription  (str): Prescribed medication or treatment
        notes         (str): Optional additional notes (default empty)
    Returns:
        dict or None: Report record if successful, None otherwise
    """
    global report_id_counter

    # Ensure both patient and doctor are valid
    patient = get_patient_by_id(patient_id)
    doctor = get_doctor_by_id(doctor_id)

    if not patient:
        print(f"[ERROR] Cannot create report — Patient ID {patient_id} not found.")
        return None
    if not doctor:
        print(f"[ERROR] Cannot create report — Doctor ID {doctor_id} not found.")
        return None

    report = {
        "id": report_id_counter,
        "patient_id": patient_id,
        "patient_name": patient["name"],
        "doctor_id": doctor_id,
        "doctor_name": doctor["name"],
        "diagnosis": diagnosis,
        "prescription": prescription,
        "notes": notes
    }
    reports.append(report)
    report_id_counter += 1
    print(f"[SUCCESS] Medical report created for '{patient['name']}' by Dr. '{doctor['name']}'.")
    return report


def get_reports_by_patient(patient_id):
    """
    Retrieve all medical reports for a specific patient.
    Parameters:
        patient_id (int): The patient's ID
    Returns:
        list: All reports belonging to this patient
    """
    return [r for r in reports if r["patient_id"] == patient_id]


def get_all_reports():
    """
    Retrieve all medical reports in the system.
    Returns:
        list: Full list of all reports
    """
    return reports
