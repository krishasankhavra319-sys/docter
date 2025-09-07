from setup_database import *

def add_patient(name, age, contact, address, medical_history, gender):
    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO patients (name, age, contact, address, medical_history, gender)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, age, contact, address, medical_history, gender))
    
    conn.commit()
    conn.close()

def get_all_patients():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("""
        SELECT id, name, age, contact, address, medical_history, gender FROM patients
    """)
    patients = c.fetchall()
    conn.close()
    return patients

def delete_patient(patient_id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM patients WHERE id = ?", (patient_id,))
    conn.commit()
    conn.close()
