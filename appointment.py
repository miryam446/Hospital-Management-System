# ============================================================
# Module: appointment.py
# Description: Handles booking, cancelling, and viewing
#              appointments between patients and doctors
# ============================================================

from modules.patient import get_patient_by_id
from modules.doctor import get_doctor_by_id

# In-memory storage for appointments
appointments = []
appointment_id_counter = 1


def book_appointment(patient_id, doctor_id, date, time):
    """
    Book a new appointment for a patient with a doctor.
    Parameters:
        patient_id (int): ID of the patient
        doctor_id  (int): ID of the doctor
        date       (str): Appointment date (e.g. '2025-06-01')
        time       (str): Appointment time (e.g. '10:00 AM')
    Returns:
        dict or None: Appointment record if successful, None otherwise
    """
    global appointment_id_counter

    # Validate patient and doctor exist before booking
    patient = get_patient_by_id(patient_id)
    doctor = get_doctor_by_id(doctor_id)

    if not patient:
        print(f"[ERROR] Patient ID {patient_id} does not exist.")
        return None
    if not doctor:
        print(f"[ERROR] Doctor ID {doctor_id} does not exist.")
        return None

    appointment = {
        "id": appointment_id_counter,
        "patient_id": patient_id,
        "patient_name": patient["name"],
        "doctor_id": doctor_id,
        "doctor_name": doctor["name"],
        "date": date,
        "time": time,
        "status": "Scheduled"   # Possible: Scheduled, Completed, Cancelled
    }
    appointments.append(appointment)
    appointment_id_counter += 1
    print(f"[SUCCESS] Appointment booked: {patient['name']} with Dr. {doctor['name']} on {date} at {time}.")
    return appointment


def cancel_appointment(appointment_id):
    """
    Cancel an existing appointment by changing its status.
    Parameters:
        appointment_id (int): The ID of the appointment to cancel
    Returns:
        bool: True if cancelled, False if not found
    """
    for appt in appointments:
        if appt["id"] == appointment_id:
            appt["status"] = "Cancelled"
            print(f"[SUCCESS] Appointment ID {appointment_id} has been cancelled.")
            return True
    print(f"[ERROR] Appointment ID {appointment_id} not found.")
    return False


def complete_appointment(appointment_id):
    """
    Mark an appointment as completed.
    Parameters:
        appointment_id (int): The ID of the appointment to complete
    Returns:
        bool: True if marked complete, False if not found
    """
    for appt in appointments:
        if appt["id"] == appointment_id:
            appt["status"] = "Completed"
            print(f"[SUCCESS] Appointment ID {appointment_id} marked as Completed.")
            return True
    print(f"[ERROR] Appointment ID {appointment_id} not found.")
    return False


def get_appointments_by_patient(patient_id):
    """
    Get all appointments for a specific patient.
    Parameters:
        patient_id (int): The patient's ID
    Returns:
        list: All appointments matching the patient ID
    """
    return [a for a in appointments if a["patient_id"] == patient_id]


def get_all_appointments():
    """
    Retrieve all appointments in the system.
    Returns:
        list: Full list of appointment records
    """
    return appointments
