# ============================================================
# Module: doctor.py
# Description: Handles all doctor-related operations
#              (Add, View, Find by specialization)
# ============================================================

# In-memory storage for doctors
doctors = []
doctor_id_counter = 1


def add_doctor(name, specialization, phone):
    """
    Register a new doctor in the system.
    Parameters:
        name           (str): Full name of the doctor
        specialization (str): Medical specialization (e.g. Cardiology)
        phone          (str): Contact phone number
    Returns:
        dict: The newly created doctor record
    """
    global doctor_id_counter

    doctor = {
        "id": doctor_id_counter,
        "name": name,
        "specialization": specialization,
        "phone": phone
    }
    doctors.append(doctor)
    doctor_id_counter += 1
    print(f"[SUCCESS] Dr. '{name}' added with ID {doctor['id']}.")
    return doctor


def get_all_doctors():
    """
    Retrieve all registered doctors.
    Returns:
        list: List of all doctor records
    """
    return doctors


def get_doctor_by_id(doctor_id):
    """
    Find a doctor by their unique ID.
    Parameters:
        doctor_id (int): The ID of the doctor to find
    Returns:
        dict or None: Doctor record if found, None otherwise
    """
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor
    return None


def get_doctors_by_specialization(specialization):
    """
    Find all doctors with a given specialization.
    Parameters:
        specialization (str): The medical field to search for
    Returns:
        list: List of matching doctor records
    """
    return [d for d in doctors if d["specialization"].lower() == specialization.lower()]
