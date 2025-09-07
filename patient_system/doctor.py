from setup_database import *
from tkinter import messagebox

# Function to insert doctor data into the database
def add_doctor(name, specialization, availability, contact):
    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT INTO doctors (name, specialization, availability, contact)
            VALUES (?, ?, ?, ?)
        ''', (name, specialization, availability, contact))
        conn.commit()
    except Exception as e:
        messagebox.showerror("Database Error", f"Error: {str(e)}")

# Function to fetch doctor data from the database
def fetch_doctors():
    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM doctors")
    return cursor.fetchall()

def fetch_doctors_list():
    conn = sqlite3.connect('hospital.db')
    cursor = conn.cursor()
    cursor.execute("SELECT doctor_id, name FROM doctors")
    doctors = cursor.fetchall()
    conn.close()
    return doctors
    # return [f"{doc[0]} - {doc[1]}" for doc in doctors]

# New function to delete a patient
def delete_doctor(doctor_id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM doctors WHERE doctor_id = ?", (doctor_id,))
    conn.commit()
    conn.close()