# ============================================================
# File: tests/test_all.py
# Description: Testing file for Hospital Management System
#              Covers: Unit, Integration, Static, Dynamic tests
# ============================================================

import sys
import os

# Add parent directory to path so we can import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import modules.patient as patient_module
import modules.doctor as doctor_module
import modules.appointment as appointment_module
import modules.medical_report as report_module


# ─────────────────────────────────────────────
# HELPER: Reset all data before each test group
# ─────────────────────────────────────────────
def reset_all():
    """Reset all in-memory data and ID counters before each test."""
    patient_module.patients.clear()
    patient_module.patient_id_counter = 1

    doctor_module.doctors.clear()
    doctor_module.doctor_id_counter = 1

    appointment_module.appointments.clear()
    appointment_module.appointment_id_counter = 1

    report_module.reports.clear()
    report_module.report_id_counter = 1


# ============================================================
# UNIT TESTS — Test each function in isolation
# ============================================================

def test_add_patient():
    """Unit Test: Adding a patient returns correct record."""
    reset_all()
    p = patient_module.add_patient("Ali Salem", 30, "Male", "0500000001", "Flu")
    assert p["name"] == "Ali Salem",      "Name should be Ali Salem"
    assert p["age"] == 30,                "Age should be 30"
    assert p["id"] == 1,                  "First patient ID should be 1"
    print("[PASS] test_add_patient")


def test_get_patient_by_id():
    """Unit Test: Retrieve a patient using their ID."""
    reset_all()
    patient_module.add_patient("Mona Adel", 25, "Female", "0500000002", "Anemia")
    result = patient_module.get_patient_by_id(1)
    assert result is not None,            "Patient should be found"
    assert result["name"] == "Mona Adel", "Name should match"
    print("[PASS] test_get_patient_by_id")


def test_get_patient_not_found():
    """Unit Test: Searching for non-existent patient returns None."""
    reset_all()
    result = patient_module.get_patient_by_id(999)
    assert result is None, "Should return None for missing patient"
    print("[PASS] test_get_patient_not_found")


def test_update_patient():
    """Unit Test: Updating patient fields works correctly."""
    reset_all()
    patient_module.add_patient("Reem Nasser", 22, "Female", "0500000003", "Cold")
    success = patient_module.update_patient(1, age=23, diagnosis="Recovered")
    p = patient_module.get_patient_by_id(1)
    assert success is True,               "Update should return True"
    assert p["age"] == 23,                "Age should be updated to 23"
    assert p["diagnosis"] == "Recovered", "Diagnosis should be updated"
    print("[PASS] test_update_patient")


def test_delete_patient():
    """Unit Test: Deleting a patient removes them from the system."""
    reset_all()
    patient_module.add_patient("Omar Faris", 40, "Male", "0500000004", "Diabetes")
    result = patient_module.delete_patient(1)
    assert result is True,                       "Delete should return True"
    assert patient_module.get_patient_by_id(1) is None, "Patient should be gone"
    print("[PASS] test_delete_patient")


def test_add_doctor():
    """Unit Test: Adding a doctor returns correct record."""
    reset_all()
    d = doctor_module.add_doctor("Dr. Khalid", "Cardiology", "0511111111")
    assert d["name"] == "Dr. Khalid",         "Name should match"
    assert d["specialization"] == "Cardiology","Specialization should match"
    print("[PASS] test_add_doctor")


def test_get_doctors_by_specialization():
    """Unit Test: Filter doctors by specialization."""
    reset_all()
    doctor_module.add_doctor("Dr. Layla", "Neurology", "0522222222")
    doctor_module.add_doctor("Dr. Hamad", "Cardiology", "0533333333")
    results = doctor_module.get_doctors_by_specialization("Neurology")
    assert len(results) == 1,             "Should find exactly 1 neurologist"
    assert results[0]["name"] == "Dr. Layla", "Name should match"
    print("[PASS] test_get_doctors_by_specialization")


def test_book_appointment():
    """Unit Test: Booking an appointment with valid IDs succeeds."""
    reset_all()
    patient_module.add_patient("Sara Ali", 30, "Female", "0544444444", "Headache")
    doctor_module.add_doctor("Dr. Yousef", "Neurology", "0555555555")
    appt = appointment_module.book_appointment(1, 1, "2025-07-01", "10:00 AM")
    assert appt is not None,             "Appointment should be created"
    assert appt["status"] == "Scheduled","Status should be Scheduled"
    print("[PASS] test_book_appointment")


def test_cancel_appointment():
    """Unit Test: Cancelling an appointment changes its status."""
    reset_all()
    patient_module.add_patient("Nora Hamad", 35, "Female", "0566666666", "Back Pain")
    doctor_module.add_doctor("Dr. Amira", "Orthopedics", "0577777777")
    appointment_module.book_appointment(1, 1, "2025-07-05", "02:00 PM")
    result = appointment_module.cancel_appointment(1)
    appt = appointment_module.appointments[0]
    assert result is True,               "Cancel should return True"
    assert appt["status"] == "Cancelled","Status should be Cancelled"
    print("[PASS] test_cancel_appointment")


def test_add_medical_report():
    """Unit Test: Adding a report with valid patient/doctor works."""
    reset_all()
    patient_module.add_patient("Hessa Jaber", 29, "Female", "0588888888", "Asthma")
    doctor_module.add_doctor("Dr. Faisal", "Pulmonology", "0599999999")
    r = report_module.add_report(1, 1, "Mild Asthma", "Ventolin inhaler", "Avoid dust")
    assert r is not None,                       "Report should be created"
    assert r["diagnosis"] == "Mild Asthma",     "Diagnosis should match"
    assert r["prescription"] == "Ventolin inhaler", "Prescription should match"
    print("[PASS] test_add_medical_report")


# ============================================================
# INTEGRATION TESTS — Test modules working together
# ============================================================

def test_full_patient_flow():
    """
    Integration Test: Full workflow —
    Add patient → Book appointment → Add report → Cancel appointment
    """
    reset_all()

    # Step 1: Add a doctor and a patient
    doctor_module.add_doctor("Dr. Mariam", "General", "0500000010")
    patient_module.add_patient("Abdullah Saad", 50, "Male", "0500000011", "Fever")

    # Step 2: Book appointment
    appt = appointment_module.book_appointment(1, 1, "2025-08-01", "08:00 AM")
    assert appt is not None, "Appointment should exist"

    # Step 3: Add medical report after the visit
    report = report_module.add_report(1, 1, "Viral Fever", "Paracetamol 500mg", "Rest and fluids")
    assert report is not None, "Report should exist"

    # Step 4: Complete the appointment
    appointment_module.complete_appointment(1)
    assert appointment_module.appointments[0]["status"] == "Completed", "Should be Completed"

    # Step 5: Verify report is linked to patient
    patient_reports = report_module.get_reports_by_patient(1)
    assert len(patient_reports) == 1, "Patient should have 1 report"

    print("[PASS] test_full_patient_flow")


def test_invalid_appointment_no_patient():
    """
    Integration Test: Booking appointment for non-existent patient fails.
    """
    reset_all()
    doctor_module.add_doctor("Dr. Test", "General", "0500000020")
    appt = appointment_module.book_appointment(999, 1, "2025-09-01", "09:00 AM")
    assert appt is None, "Should fail — patient doesn't exist"
    print("[PASS] test_invalid_appointment_no_patient")


def test_invalid_report_no_doctor():
    """
    Integration Test: Creating report with non-existent doctor fails.
    """
    reset_all()
    patient_module.add_patient("Test Patient", 30, "Male", "0500000030", "Unknown")
    report = report_module.add_report(1, 999, "Test", "Test medicine")
    assert report is None, "Should fail — doctor doesn't exist"
    print("[PASS] test_invalid_report_no_doctor")


# ============================================================
# STATIC TEST — Code/logic review (manual checklist)
# ============================================================

def static_test_review():
    """
    Static Test: Checks that all modules have required functions.
    (Simulates a code review without running the logic)
    """
    # Verify patient module has all required functions
    assert hasattr(patient_module, 'add_patient'),       "Missing: add_patient"
    assert hasattr(patient_module, 'get_patient_by_id'), "Missing: get_patient_by_id"
    assert hasattr(patient_module, 'update_patient'),    "Missing: update_patient"
    assert hasattr(patient_module, 'delete_patient'),    "Missing: delete_patient"

    # Verify doctor module
    assert hasattr(doctor_module, 'add_doctor'),         "Missing: add_doctor"
    assert hasattr(doctor_module, 'get_all_doctors'),    "Missing: get_all_doctors"

    # Verify appointment module
    assert hasattr(appointment_module, 'book_appointment'),   "Missing: book_appointment"
    assert hasattr(appointment_module, 'cancel_appointment'), "Missing: cancel_appointment"

    # Verify report module
    assert hasattr(report_module, 'add_report'),              "Missing: add_report"
    assert hasattr(report_module, 'get_reports_by_patient'),  "Missing: get_reports_by_patient"

    print("[PASS] static_test_review — All required functions exist")


# ============================================================
# DYNAMIC TEST — Run system with live inputs/outputs
# ============================================================

def dynamic_test_system_output():
    """
    Dynamic Test: Run the full system and verify live output/behavior
    by checking real return values during execution.
    """
    reset_all()

    # Dynamically add data and check live state
    d = doctor_module.add_doctor("Dr. Dynamic", "Surgery", "0500000099")
    p = patient_module.add_patient("Dynamic Patient", 40, "Male", "0500000098", "Appendix")

    # Dynamically verify counts
    assert len(doctor_module.get_all_doctors()) == 1,  "Should have 1 doctor"
    assert len(patient_module.get_all_patients()) == 1, "Should have 1 patient"

    # Book and verify
    appt = appointment_module.book_appointment(p["id"], d["id"], "2025-10-01", "07:00 AM")
    assert len(appointment_module.get_all_appointments()) == 1, "Should have 1 appointment"

    # Add report and verify
    r = report_module.add_report(p["id"], d["id"], "Appendicitis", "Surgery required")
    assert len(report_module.get_all_reports()) == 1, "Should have 1 report"

    print("[PASS] dynamic_test_system_output")


# ============================================================
# RUN ALL TESTS
# ============================================================

if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("   RUNNING UNIT TESTS")
    print("=" * 50)
    test_add_patient()
    test_get_patient_by_id()
    test_get_patient_not_found()
    test_update_patient()
    test_delete_patient()
    test_add_doctor()
    test_get_doctors_by_specialization()
    test_book_appointment()
    test_cancel_appointment()
    test_add_medical_report()

    print("\n" + "=" * 50)
    print("   RUNNING INTEGRATION TESTS")
    print("=" * 50)
    test_full_patient_flow()
    test_invalid_appointment_no_patient()
    test_invalid_report_no_doctor()

    print("\n" + "=" * 50)
    print("   RUNNING STATIC TEST")
    print("=" * 50)
    static_test_review()

    print("\n" + "=" * 50)
    print("   RUNNING DYNAMIC TEST")
    print("=" * 50)
    dynamic_test_system_output()

    print("\n" + "=" * 50)
    print("   ALL TESTS PASSED SUCCESSFULLY")
    print("=" * 50)
