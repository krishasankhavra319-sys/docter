import sqlite3

def enable_foreign_keys(conn):
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    conn.commit()

# Create a connection to the SQLite database
conn = sqlite3.connect('hospital.db')
enable_foreign_keys(conn)
c = conn.cursor()

# Create tables if they do not exist
c.execute('''
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    contact TEXT NOT NULL,
    address TEXT NOT NULL,
    medical_history TEXT NOT NULL,
    gender TEXT NOT NULL,
    doctor_id INTEGER,
    FOREIGN KEY (doctor_id) REFERENCES doctors (doctor_id)
)
''')

# Creating doctors table
c.execute('''
CREATE TABLE IF NOT EXISTS doctors (
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL,
    availability TEXT NOT NULL,
    contact TEXT NOT NULL
)
''')

# Creating appointment table
c.execute('''
CREATE TABLE IF NOT EXISTS appointments (
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    doctor_id INTEGER,
    appointment_date TEXT,
    appointment_time TEXT,
    FOREIGN KEY (patient_id) REFERENCES patients(id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
)
''')

conn.commit()
conn.close()
