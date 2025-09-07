import sqlite3


def book_appointment(patient_id, doctor_id, appointment_date, appointment_time):
    try:
        conn = sqlite3.connect('hospital.db')
        c = conn.cursor()
        c.execute('''
            INSERT INTO appointments (patient_id, doctor_id, appointment_date, appointment_time)
            VALUES (?, ?, ?, ?)
        ''', (patient_id, doctor_id, appointment_date, appointment_time))

        conn.commit()
        conn.close()
    except sqlite3.Error as e:
        print(f"An error occurred: {e}")

def get_all_appointments():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute('SELECT appointments.appointment_id, patients.name AS patient_name, doctors.name AS doctor_name, appointments.appointment_date, appointments.appointment_time '
              'FROM appointments '
              'JOIN patients ON appointments.patient_id = patients.id '
              'JOIN doctors ON appointments.doctor_id = doctors.doctor_id')
    return c.fetchall()

def delete_appointment(appointment_id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM appointments WHERE appointment_id=?", (appointment_id,))
    conn.commit()
    conn.close()