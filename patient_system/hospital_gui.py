import tkinter as tk
from tkinter import messagebox, ttk, font
from patient import *
from doctor import *
from setup_database import *
from tkcalendar import DateEntry  
from appointment import *

root = tk.Tk()
root.title("Patient Appointment System")
root.geometry("550x550")  


# Function to handle adding a patient
def handle_add_patient():
    name = name_entry.get()
    age = age_entry.get()
    contact = contact_entry.get()
    address = address_entry.get()
    medical_history = medical_history_entry.get('1.0', tk.END)
    gender = gender_var.get()
    # selected_doctor = doctor_combobox.get()

    if name and age and contact and address and medical_history and gender:
        # doctor_id = selected_doctor.split(' - ')[0] 
        # Add the patient with the selected doctor
        add_patient(name, age, contact, address, medical_history, gender)
        # add_patient(name, age, contact, address, medical_history, gender, doctor_id)
        messagebox.showinfo("Success", "Patient added successfully!")
        clear_entries()
    else:
        messagebox.showwarning("Input Error", "Please fill in all fields.")

# Function to clear the entry fields
def clear_entries():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    contact_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    medical_history_entry.delete('1.0', tk.END)
    gender_var.set(None)
    # doctor_combobox.delete(0, tk.END)

# New function to display all patients
def view_patients():
    view_window = tk.Toplevel(root)
    view_window.title("View Patient Details")
    
    # Define columns and set them up
    tree = ttk.Treeview(view_window, columns=(
        'ID', 'Name', 'Age', 'Contact', 'Address', 'Medical History', 
        'Gender'), show='headings')
    
    # Define headings for each column
    tree.heading('ID', text='ID')
    tree.heading('Name', text='Name')
    tree.heading('Age', text='Age')
    tree.heading('Contact', text='Contact')
    tree.heading('Address', text='Address')
    tree.heading('Medical History', text='Medical History')
    tree.heading('Gender', text='Gender')

    # Set column formatting (width and alignment)
    tree.column('ID', width=50, anchor='center')
    tree.column('Name', width=150, anchor='w')  # Left-align for name
    tree.column('Age', width=50, anchor='center')
    tree.column('Contact', width=100, anchor='center')
    tree.column('Address', width=150, anchor='w')  # Left-align
    tree.column('Medical History', width=200, anchor='w')  # Left-align
    tree.column('Gender', width=100, anchor='center')

    # Style the headings (add padding for better readability)
    style = ttk.Style()
    style.configure("Treeview.Heading", padding=(10, 5))

    tree.pack(fill=tk.BOTH, expand=True)

    # Fetch patient data from the database
    patients = get_all_patients()  # Ensure this returns tuples in the correct order
    
    # Insert patient data into the Treeview (Ensure the data matches the order of columns)
    for patient in patients:
        # Ensure each 'patient' tuple contains data in this order:
        # (ID, Name, Age, Contact, Address, Medical History, Gender, Doctor Assigned)
        tree.insert('', tk.END, values=(
            patient[0],  # Patient ID
            patient[1],  # Patient Name
            patient[2],  # Patient Age
            patient[3],  # Contact
            patient[4],  # Address
            patient[5],  # Medical History
            patient[6],  # Gender
            # patient[7]  # Doctor Assigned
        ))

    # Function to delete the selected patient
    def delete_selected_patient():
        selected_item = tree.selection()
        if selected_item:
            patient_id = tree.item(selected_item[0], 'values')[0]
            confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete patient ID {patient_id}?")
            if confirm:
                delete_patient(patient_id)
                tree.delete(selected_item[0])
                messagebox.showinfo("Success", "Patient deleted successfully!")
        else:
            messagebox.showwarning("Selection Error", "No patient selected.")

    # Add a delete button below the table
    delete_button = tk.Button(view_window, text="Delete Patient", command=delete_selected_patient)
    delete_button.pack(pady=10)

# Function to open a new window for adding doctors
def open_add_doctor_window():
    add_doctor_window = tk.Toplevel(root)
    add_doctor_window.title("Add Doctor")
    add_doctor_window.geometry("400x350")

    frame = tk.Frame(add_doctor_window)
    frame.pack(pady=20, padx=20)  

    tk.Label(frame, text="Add Doctor", font=("Helvetica", 18, "bold")).grid(row=0, column=0, columnspan=2, pady=(10, 20))

    # Doctor Name
    tk.Label(frame, text="Doctor Name:").grid(row=1, column=0, padx=10, pady=5, sticky=tk.W)
    global doctor_name_entry
    doctor_name_entry = tk.Entry(frame, width=30)
    doctor_name_entry.grid(row=1, column=1, padx=10, pady=5)

    # Specialization
    tk.Label(frame, text="Specialization:").grid(row=2, column=0, padx=10, pady=5, sticky=tk.W)
    global specialization_entry
    specialization_entry = tk.Entry(frame, width=30)
    specialization_entry.grid(row=2, column=1, padx=10, pady=5)

    # Availability
    tk.Label(frame, text="Availability:").grid(row=3, column=0, padx=10, pady=5, sticky=tk.W)
    global availability_entry
    availability_entry = tk.Entry(frame, width=30)
    availability_entry.grid(row=3, column=1, padx=10, pady=5)

    # Contact Information
    tk.Label(frame, text="Contact Information:").grid(row=4, column=0, padx=10, pady=5, sticky=tk.W)
    global contact_entry
    contact_entry = tk.Entry(frame, width=30)
    contact_entry.grid(row=4, column=1, padx=10, pady=5)

    def handle_add_doctor():
        doctor_name = doctor_name_entry.get()
        specialization = specialization_entry.get()
        availability = availability_entry.get()
        contact_info = contact_entry.get()

        if doctor_name and specialization and availability and contact_info:
            add_doctor(doctor_name, specialization, availability, contact_info)
            messagebox.showinfo("Success", "Doctor added successfully!")
            doctor_name_entry.delete(0, tk.END)
            specialization_entry.delete(0, tk.END)
            availability_entry.delete(0, tk.END)
            contact_entry.delete(0, tk.END)
            add_doctor_window.destroy()
        else:
            messagebox.showwarning("Input Error", "Please fill in all fields.")

    # Add Doctor Button
    add_doctor_button = tk.Button(frame, text="Add Doctor", command=handle_add_doctor)
    add_doctor_button.grid(row=5, column=0, columnspan=2, pady=20)

# Function to view all doctors in a new window
def open_view_doctors_window():
    view_doctors_window = tk.Toplevel(root)
    view_doctors_window.title("View Doctors")
    view_doctors_window.geometry("960x350")

    columns = ('id', 'name', 'specialization', 'availability', 'contact')
    tree = ttk.Treeview(view_doctors_window, columns=columns, show='headings')
    tree.heading('id', text='ID')
    tree.heading('name', text='Name')
    tree.heading('specialization', text='Specialization')
    tree.heading('availability', text='Availability')
    tree.heading('contact', text='Contact')
    tree.pack(fill=tk.BOTH, expand=True)

    doctors = fetch_doctors()
    for doctor in doctors:
        tree.insert('', tk.END, values=doctor)

    def delete_selected_doctor():
        selected_item = tree.selection()
        if selected_item:
            doctor_id = tree.item(selected_item[0], 'values')[0]
            confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete this doctor {doctor_id}?")
            if confirm:
            # Call the delete function to remove the patient from the database
                delete_doctor(doctor_id)
            
            # Remove the selected item from the Treeview
                tree.delete(selected_item[0])
            
            # Display success message
                messagebox.showinfo("Success", "Doctor deleted successfully!")
        else:
            messagebox.showwarning("Selection Error", "No doctor selected.")
    # Scrollbar for the Treeview
    scrollbar = ttk.Scrollbar(view_doctors_window, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    delete_button = tk.Button(view_doctors_window, text="Delete Doctor", command=delete_selected_doctor)
    delete_button.pack()
# Function to open a new window for adding a patient
def open_add_patient_window():
    add_patient_window = tk.Toplevel(root)
    add_patient_window.title("Add Patient")
    add_patient_window.geometry("400x480")

    tk.Label(add_patient_window, text="Add Patient", font=("Helvetica", 18, "bold")).pack(pady=(20, 10))

    # Name Row
    name_frame = tk.Frame(add_patient_window)
    name_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(name_frame, text="Name:", width=10).pack(side="left")
    global name_entry
    name_entry = tk.Entry(name_frame, width=30)
    name_entry.pack(side="left")

    # Age Row
    age_frame = tk.Frame(add_patient_window)
    age_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(age_frame, text="Age:", width=10).pack(side="left")
    global age_entry
    age_entry = tk.Entry(age_frame, width=30)
    age_entry.pack(side="left")

    # Contact Row
    contact_frame = tk.Frame(add_patient_window)
    contact_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(contact_frame, text="Contact:", width=10).pack(side="left")
    global contact_entry
    contact_entry = tk.Entry(contact_frame, width=30)
    contact_entry.pack(side="left")

    # Address Row
    address_frame = tk.Frame(add_patient_window)
    address_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(address_frame, text="Address:", width=10).pack(side="left")
    global address_entry
    address_entry = tk.Entry(address_frame, width=30)
    address_entry.pack(side="left")

    # Gender Row
    gender_frame = tk.Frame(add_patient_window)
    gender_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(gender_frame, text="Gender:", width=10).pack(side="left")
    global gender_var
    gender_var = tk.StringVar(value="Male")  # default value
    tk.Radiobutton(gender_frame, text="Male", variable=gender_var, value="Male").pack(side="left")
    tk.Radiobutton(gender_frame, text="Female", variable=gender_var, value="Female").pack(side="left")
    tk.Radiobutton(gender_frame, text="Other", variable=gender_var, value="Other").pack(side="left")

    # Medical History Row (multi-line input)
    medical_history_frame = tk.Frame(add_patient_window)
    medical_history_frame.pack(pady=10, padx=10, anchor='w')
    tk.Label(medical_history_frame, text="Medical History:", width=15).pack(side="left")
    global medical_history_entry
    medical_history_entry = tk.Text(medical_history_frame, width=30, height=5)
    medical_history_entry.pack(side="left")

    # doctor_frame = tk.Frame(add_patient_window)
    # doctor_frame.pack(pady=(10, 0), anchor='w')
    # tk.Label(doctor_frame, text="Assign Doctor:", width=15).pack(side="left")

    # global doctor_combobox
    # doctor_combobox = ttk.Combobox(doctor_frame, width=28)
    # doctors_list = fetch_doctors_list()  # Function to get list of doctors from DB
    # doctor_combobox['values'] = doctors_list
    # doctor_combobox.pack(side="left", padx=(10, 0))

    # Add Patient Button
    add_button = tk.Button(add_patient_window, text="Add Patient", command=handle_add_patient)
    add_button.pack(pady=20)

def open_book_appointment_window():
    appointment_window = tk.Toplevel(root)
    appointment_window.title("Book Appointment")
    appointment_window.geometry("400x420")

    tk.Label(appointment_window, text="Book Appointment", font=("Helvetica", 18, "bold")).pack(pady=(20, 10))

    # Patient Selection
    tk.Label(appointment_window, text="Select Patient:").pack(pady=(10, 0))
    patient_var = tk.StringVar(value="Select Patient")
    patient_dropdown = ttk.Combobox(appointment_window, textvariable=patient_var, state="readonly", width=30)
    patient_dropdown['values'] = [f"{patient[0]} - {patient[1]}" for patient in get_all_patients()]  # patient[0]=ID, patient[1]=Name
    patient_dropdown.pack(pady=(0, 10))

    # Doctor Selection
    tk.Label(appointment_window, text="Select Doctor:").pack(pady=(10, 0))
    doctor_var = tk.StringVar(value="Select Doctor")
    doctor_dropdown = ttk.Combobox(appointment_window, textvariable=doctor_var, state="readonly", width=30)
    doctor_dropdown['values'] = [f"{doctor[0]} - {doctor[1]}" for doctor in fetch_doctors_list()]  # doctor[0]=ID, doctor[1]=Name
    doctor_dropdown.pack(pady=(0, 10))

    # Appointment Date
    tk.Label(appointment_window, text="Select Date:").pack(pady=(10, 0))
    date_entry = DateEntry(appointment_window, width=30, background='darkblue', foreground='white', borderwidth=2)
    date_entry.pack(pady=(0, 10))

    # Appointment Time
    tk.Label(appointment_window, text="Select Time (HH:MM):").pack(pady=(10, 0))
    time_entry = tk.Entry(appointment_window, width=30)
    time_entry.pack(pady=(0, 10))

    # Button to confirm booking
    def handle_book_appointment():
        selected_patient = patient_dropdown.get()
        selected_doctor = doctor_dropdown.get()
        appointment_date = date_entry.get()
        appointment_time = time_entry.get()

        if selected_patient and selected_doctor and appointment_date and appointment_time:
            if selected_patient != "Select Patient" and selected_doctor != "Select Doctor":
                patient_id = selected_patient.split(" - ")[0]
                doctor_id = selected_doctor.split(" - ")[0]
                book_appointment(patient_id, doctor_id, appointment_date, appointment_time)
                messagebox.showinfo("Success", "Appointment booked successfully!")
                appointment_window.destroy()
            else:
                messagebox.showwarning("Input Error", "Please select valid Patient and Doctor.")
        else:
            messagebox.showwarning("Input Error", "Please fill in all fields.")

    book_button = tk.Button(appointment_window, text="Book Appointment", command=handle_book_appointment)
    book_button.pack(pady=20)

# Function to view appointments
def view_appointments():
    view_window = tk.Toplevel(root)
    view_window.title("View Appointments")

    tree = ttk.Treeview(view_window, columns=('ID', 'Patient Name', 'Doctor Name', 'Date', 'Time'), show='headings')
    tree.heading('ID', text='ID')
    tree.heading('Patient Name', text='Patient Name')
    tree.heading('Doctor Name', text='Doctor Name')
    tree.heading('Date', text='Date')
    tree.heading('Time', text='Time')

    tree.column('ID', width=50)
    tree.column('Patient Name', width=150)
    tree.column('Doctor Name', width=150)
    tree.column('Date', width=100)
    tree.column('Time', width=100)

    tree.pack(fill=tk.BOTH, expand=True)

    appointments = get_all_appointments()
    for appointment in appointments:
        tree.insert('', tk.END, values=appointment)

    def delete_selected_appointment():
        selected_item = tree.selection()
        if selected_item:
            appointment_id = tree.item(selected_item[0], 'values')[0]
            delete_appointment(appointment_id)  # Assumes you have a delete_appointment function
            messagebox.showinfo("Success", "Appointment deleted successfully!")
            view_window.destroy()  # Close the view window after deleting
        else:
            messagebox.showwarning("Selection Error", "No appointment selected.")

    # Delete button
    delete_button = tk.Button(view_window, text="Delete Appointment", command=delete_selected_appointment)
    delete_button.pack(pady=10)

window_width = 400
window_height = 530
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
position_top = int(screen_height / 2 - window_height / 2)
position_right = int(screen_width / 2 - window_width / 2)
root.geometry(f'{window_width}x{window_height}+{position_right}+{position_top}')

default_font = font.nametofont("TkDefaultFont")
default_font.configure(size=11)
tk.Label(root, text="Patient Appointment System", font=("Helvetica", 18, "bold")).pack(pady=(20, 10))

tk.Button(root, text="Add Patient", command=open_add_patient_window).pack(pady=20)
tk.Button(root, text="View Patients", command=view_patients).pack(pady=20)
tk.Button(root, text="Add Doctor", command=open_add_doctor_window).pack(pady=20)
tk.Button(root, text="View Doctors", command=open_view_doctors_window).pack(pady=20)
tk.Button(root, text="Book Appointment", command=open_book_appointment_window).pack(pady=20)
tk.Button(root, text="View Appointments", command=view_appointments).pack(pady=20)

# Run the application
root.mainloop()