# ============================================================
# File: main.py
# Description: Main entry point for the Hospital Management
#              System. Demonstrates all modules working together.
# ============================================================

from modules.patient import add_patient, get_all_patients
from modules.doctor import add_doctor, get_all_doctors
from modules.appointment import book_appointment, get_all_appointments, cancel_appointment
from modules.medical_report import add_report, get_reports_by_patient


def display_separator(title):
    """Print a formatted section separator for readability."""
    print("\n" + "=" * 50)
    print(f"  {title}")
    print("=" * 50)


def main():
    """
    Main function — runs a demo of the Hospital Management System.
    Adds sample data and exercises all four modules.
    """

    # ── 1. Add Doctors ─────────────────────────────────────
    display_separator("Adding Doctors")
    add_doctor("Ahmed Al-Rashid", "Cardiology", "0501234567")
    add_doctor("Sara Al-Qahtani", "Neurology",  "0507654321")

    # ── 2. Add Patients ────────────────────────────────────
    display_separator("Adding Patients")
    add_patient("Fatima Hassan",  28, "Female", "0551112222", "Hypertension")
    add_patient("Khalid Mansour", 45, "Male",   "0553334444", "Migraine")

    # ── 3. Book Appointments ───────────────────────────────
    display_separator("Booking Appointments")
    book_appointment(patient_id=1, doctor_id=1, date="2025-06-10", time="09:00 AM")
    book_appointment(patient_id=2, doctor_id=2, date="2025-06-11", time="11:00 AM")

    # ── 4. Add Medical Reports ─────────────────────────────
    display_separator("Adding Medical Reports")
    add_report(
        patient_id=1,
        doctor_id=1,
        diagnosis="Stage 1 Hypertension",
        prescription="Amlodipine 5mg daily",
        notes="Follow up in 4 weeks"
    )
    add_report(
        patient_id=2,
        doctor_id=2,
        diagnosis="Chronic Migraine",
        prescription="Sumatriptan 50mg as needed",
        notes="Avoid bright screens and stress"
    )

    # ── 5. Display Summary ─────────────────────────────────
    display_separator("All Patients")
    for p in get_all_patients():
        print(f"  [{p['id']}] {p['name']} | Age: {p['age']} | Diagnosis: {p['diagnosis']}")

    display_separator("All Doctors")
    for d in get_all_doctors():
        print(f"  [{d['id']}] Dr. {d['name']} | {d['specialization']}")

    display_separator("All Appointments")
    for a in get_all_appointments():
        print(f"  [{a['id']}] {a['patient_name']} -> Dr. {a['doctor_name']} on {a['date']} [{a['status']}]")

    display_separator("Reports for Patient ID 1")
    for r in get_reports_by_patient(1):
        print(f"  Diagnosis: {r['diagnosis']}")
        print(f"  Prescription: {r['prescription']}")
        print(f"  Notes: {r['notes']}")

    # ── 6. Cancel an appointment ───────────────────────────
    display_separator("Cancel Appointment ID 1")
    cancel_appointment(1)


if __name__ == "__main__":
    main()
