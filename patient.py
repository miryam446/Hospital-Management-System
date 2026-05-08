# ============================================================
# Module: patient.py
# Description: Handles all patient-related operations
#              (Add, View, Update, Delete)
# ============================================================

# In-memory storage for patients (list of dicts)
patients = []
patient_id_counter = 1


def add_patient(name, age, gender, phone, diagnosis):
    """
    Add a new patient to the system.
    Parameters:
        name     (str): Full name of the patient
        age      (int): Age of the patient
        gender   (str): Gender ('Male' or 'Female')
        phone    (str): Contact phone number
        diagnosis(str): Initial diagnosis
    Returns:
        dict: The newly created patient record
    """
    global patient_id_counter

    patient = {
        "id": patient_id_counter,
        "name": name,
        "age": age,
        "gender": gender,
        "phone": phone,
        "diagnosis": diagnosis
    }
    patients.append(patient)
    patient_id_counter += 1
    print(f"[SUCCESS] Patient '{name}' added with ID {patient['id']}.")
    return patient


def get_all_patients():
    """
    Retrieve all patients in the system.
    Returns:
        list: List of all patient records
    """
    return patients


def get_patient_by_id(patient_id):
    """
    Find a patient by their unique ID.
    Parameters:
        patient_id (int): The ID of the patient to find
    Returns:
        dict or None: Patient record if found, None otherwise
    """
    for patient in patients:
        if patient["id"] == patient_id:
            return patient
    return None


def update_patient(patient_id, **kwargs):
    """
    Update one or more fields of a patient record.
    Parameters:
        patient_id (int): The ID of the patient to update
        **kwargs       : Fields to update (e.g. name='Ali', age=30)
    Returns:
        bool: True if updated, False if patient not found
    """
    patient = get_patient_by_id(patient_id)
    if not patient:
        print(f"[ERROR] Patient with ID {patient_id} not found.")
        return False
    for key, value in kwargs.items():
        if key in patient:
            patient[key] = value
    print(f"[SUCCESS] Patient ID {patient_id} updated.")
    return True


def delete_patient(patient_id):
    """
    Remove a patient record from the system.
    Parameters:
        patient_id (int): The ID of the patient to delete
    Returns:
        bool: True if deleted, False if not found
    """
    global patients
    original_count = len(patients)
    patients = [p for p in patients if p["id"] != patient_id]
    if len(patients) < original_count:
        print(f"[SUCCESS] Patient ID {patient_id} deleted.")
        return True
    print(f"[ERROR] Patient with ID {patient_id} not found.")
    return False
