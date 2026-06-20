import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from database import Database
import re
import sqlite3

class Registration:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.register_student()

    def register_student(self):
        def check_student():
            roll_number = self.entry_roll_number.get()

            if not self.validate_roll_number(roll_number):
                messagebox.showerror("Error", "Roll number format is invalid. It should be in the format: 2 digits, 'P', and 4 digits (e.g., 22P-9448).")
                return

            student = self.db.fetch_query("SELECT * FROM students WHERE roll_number=?", (roll_number,))
            if student:
                self.prompt_login(roll_number)
            else:
                messagebox.showinfo("Info", "Roll number does not exist. Please register.")
                parent_window.destroy()
                self.prompt_room_selection(roll_number)

        parent_window = tk.Toplevel(self.root)
        parent_window.geometry("550x300+500+200")
        parent_window.title("Register Student")
        tk.Label(parent_window, text="Enter Student Roll Number:").pack()
        self.entry_roll_number = tk.Entry(parent_window)
        self.entry_roll_number.pack()
        tk.Button(parent_window, text="Check", command=check_student).pack()

    def prompt_login(self, roll_number):
        def submit_complaint():
            complaint = self.complaint_text.get("1.0", tk.END).strip()
            if complaint:
                student = self.db.fetch_query("SELECT name FROM students WHERE roll_number=?", (roll_number,))
                name = student[0][0]
                self.db.execute_query('''
                    INSERT INTO complaints (roll_number, name, complaint, remarks)
                    VALUES (?, ?, ?, ?)
                ''', (roll_number, name, complaint, 'Pending'))
                messagebox.showinfo("Success", "Complaint submitted successfully.")
                window.destroy()
            else:
                messagebox.showwarning("Input Error", "Please enter a complaint.")

        window = tk.Toplevel(self.root)
        window.title("Student Login")
        form_frame = tk.Frame(window)
        form_frame.pack(padx=10, pady=10)

        tk.Label(form_frame, text=f"Logged in as: {roll_number}").pack(pady=10)
        tk.Label(form_frame, text="Enter Your Complaint:").pack(pady=5)
        self.complaint_text = tk.Text(form_frame, height=4, width=30)
        self.complaint_text.pack(pady=5)
        tk.Button(form_frame, text="Submit Complaint", command=submit_complaint).pack(pady=10)

    def prompt_room_selection(self, roll_number):
        def select_room_and_bed():
            room_number = self.entry_room_number.get()
            bed_number = self.bed_combobox.get()
            self.prompt_registration(roll_number, room_number, bed_number)

        def update_bed_combobox():
            room_number = self.entry_room_number.get()
            if room_number:
                reserved_for_warden = self.db.fetch_query("SELECT reserved_for_warden FROM rooms WHERE room_number=?", (room_number,))
                if reserved_for_warden and reserved_for_warden[0][0] == 1:
                    messagebox.showerror("Error", "This room is reserved for wardens and not available for students")
                    self.bed_combobox.set('')
                    self.bed_combobox.config(values=[])
                    return

                beds = self.db.fetch_query("SELECT bed FROM students WHERE room=?", (room_number,))
                reserved_beds = [bed[0] for bed in beds]
                total_beds = self.db.fetch_query("SELECT beds FROM rooms WHERE room_number=?", (room_number,))
                if total_beds:
                    total_beds = total_beds[0][0]
                    available_beds = [str(bed) for bed in range(1, total_beds + 1) if bed not in reserved_beds]
                    if available_beds:
                        self.bed_combobox.config(values=available_beds)
                        self.bed_combobox.current(0)
                    else:
                        messagebox.showerror("Error", "This room has no available beds")
                        self.bed_combobox.set('')
                        self.bed_combobox.config(values=[])

        window = tk.Toplevel(self.root)
        window.title("Select Room and Bed")
        form_frame = tk.Frame(window)
        form_frame.pack(padx=10, pady=10)

        tk.Label(form_frame, text=f"Registering Student with Roll Number: {roll_number}").pack(pady=10)
        tree = ttk.Treeview(form_frame, columns=("Room", "Floor", "Beds", "Reserved Beds", "Status"), show='headings')
        tree.heading("Room", text="Room")
        tree.heading("Floor", text="Floor")
        tree.heading("Beds", text="Beds")
        tree.heading("Reserved Beds", text="Reserved Beds")
        tree.heading("Status", text="Status")

        rooms = self.db.fetch_query("SELECT room_number, floor, beds, reserved_beds FROM rooms")
        for room in rooms:
            room_number, floor, beds, reserved_beds = room
            status = "Available" if beds > reserved_beds else "Full"
            tree.insert("", "end", values=(room_number, floor, beds, reserved_beds, status))

        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(form_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        tk.Label(form_frame, text="Enter Room Number:").pack(pady=5)
        self.entry_room_number = tk.Entry(form_frame)
        self.entry_room_number.pack(pady=5)

        tk.Button(form_frame, text="OK", command=update_bed_combobox).pack(pady=5)

        tk.Label(form_frame, text="Choose Bed:").pack(pady=5)
        self.bed_combobox = ttk.Combobox(form_frame, state="readonly", width=15)
        self.bed_combobox.pack(pady=5)

        tk.Button(form_frame, text="Next", command=select_room_and_bed).pack(pady=10)

    def prompt_registration(self, roll_number, room_number, bed_number):
        def register():
            name = self.entry_name.get()
            year = self.entry_year.get()
            semester = self.semester_combobox.get()
            degree_program = self.degree_combobox.get()
            mobile = self.entry_mobile.get()
            cnic = self.entry_cnic.get()
            blood_group = self.blood_group_combobox.get()
            postal_address = self.postal_address_text.get("1.0", tk.END).strip()
            medical_conditions = self.medical_conditions_text.get("1.0", tk.END).strip()
            guardian_name = self.entry_guardian_name.get()
            guardian_mobile = self.entry_guardian_mobile.get()
            guardian_alt_mobile = self.entry_guardian_alt_mobile.get()

            if not self.validate_inputs(name, roll_number, year, semester, degree_program, mobile, cnic, blood_group, guardian_name, guardian_mobile):
                return

            email = self.generate_email(roll_number)

            try:
                self.db.execute_query('''
                    INSERT INTO students (
                        name, roll_number, year, semester, degree_program, mobile, cnic,
                        blood_group, postal_address, medical_conditions, room, bed,
                        guardian_name, guardian_mobile, guardian_alt_mobile, email, room_status
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'Pending')
                ''', (name, roll_number, year, semester, degree_program, mobile, cnic, blood_group,
                      postal_address, medical_conditions, room_number, bed_number, guardian_name, guardian_mobile,
                      guardian_alt_mobile, email))
                
                self.db.execute_query('''
                    INSERT INTO fees (
                        roll_number, name, email, mobile, room, bed, fee_status, fee_amount, fee_date, fine_status, fine_amount, fine_date, fine_remarks
                    ) VALUES (?, ?, ?, ?, ?, ?, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None')
                ''', (roll_number, name, email, mobile, room_number, bed_number))
                
                self.db.execute_query("UPDATE rooms SET reserved_beds = reserved_beds + 1 WHERE room_number=?", (room_number,))
                messagebox.showinfo("Success", "Student registered")
                window.destroy()
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Roll number already exists")

        window = tk.Toplevel(self.root)
        window.title("Register New Student")
        form_frame = tk.Frame(window)
        form_frame.pack(padx=10, pady=10)

        tk.Label(form_frame, text=f"Registering Student with Roll Number: {roll_number}").grid(row=0, column=0, columnspan=2, pady=10)
        
        tk.Label(form_frame, text="Enter Name:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_name = tk.Entry(form_frame)
        self.entry_name.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter Year:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_year = tk.Entry(form_frame)
        self.entry_year.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Select Semester:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=5)
        self.semester_combobox = ttk.Combobox(form_frame, values=["Select", "Fall", "Spring", "Summer"], state="readonly", width=15)
        self.semester_combobox.grid(row=3, column=1, padx=5, pady=5)
        self.semester_combobox.current(0)

        tk.Label(form_frame, text="Select Degree Program:").grid(row=4, column=0, sticky=tk.W, padx=5, pady=5)
        self.degree_combobox = ttk.Combobox(form_frame, values=["Select", "BS(CS)", "BS(SE)", "BS(EE)"], state="readonly", width=15)
        self.degree_combobox.grid(row=4, column=1, padx=5, pady=5)
        self.degree_combobox.current(0)

        tk.Label(form_frame, text="Enter Mobile No:").grid(row=5, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_mobile = tk.Entry(form_frame)
        self.entry_mobile.grid(row=5, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter CNIC No:").grid(row=6, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_cnic = tk.Entry(form_frame)
        self.entry_cnic.grid(row=6, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Select Blood Group:").grid(row=7, column=0, sticky=tk.W, padx=5, pady=5)
        self.blood_group_combobox = ttk.Combobox(form_frame, values=["Select", "A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], state="readonly", width=15)
        self.blood_group_combobox.grid(row=7, column=1, padx=5, pady=5)
        self.blood_group_combobox.current(0)

        tk.Label(form_frame, text="Enter Postal Address:").grid(row=8, column=0, sticky=tk.W, padx=5, pady=5)
        self.postal_address_text = tk.Text(form_frame, height=2, width=30)
        self.postal_address_text.grid(row=8, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter Medical Conditions (if any):").grid(row=9, column=0, sticky=tk.W, padx=5, pady=5)
        self.medical_conditions_text = tk.Text(form_frame, height=2, width=30)
        self.medical_conditions_text.grid(row=9, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter Guardian/Father Name:").grid(row=10, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_guardian_name = tk.Entry(form_frame)
        self.entry_guardian_name.grid(row=10, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter Guardian Mobile No:").grid(row=11, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_guardian_mobile = tk.Entry(form_frame)
        self.entry_guardian_mobile.grid(row=11, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Enter Guardian Alternative Mobile No:").grid(row=12, column=0, sticky=tk.W, padx=5, pady=5)
        self.entry_guardian_alt_mobile = tk.Entry(form_frame)
        self.entry_guardian_alt_mobile.grid(row=12, column=1, padx=5, pady=5)

        tk.Button(form_frame, text="Register", command=register).grid(row=13, column=0, columnspan=2, pady=10)

    def generate_email(self, roll_number):
        # Remove the '-' and the 'P' from the roll number
        cleaned_roll_number = roll_number.replace('-', '').replace('P', '', 1)
        # Add 'P' at the start and append the domain
        return f"p{cleaned_roll_number}@pwr.nu.edu.pk"

    def validate_inputs(self, name, roll_number, year, semester, degree_program, mobile, cnic, blood_group, guardian_name, guardian_mobile):
        if semester == "Select":
            messagebox.showwarning("Input Error", "Please select the semester for which hostel is required!")
            return False

        if not self.validate_name(name, "Name"):
            return False

        if not self.validate_roll_number(roll_number):
            messagebox.showwarning("Input Error", "Invalid Roll Number format. Use 22P-9448.")
            return False

        if not self.validate_year(year):
            messagebox.showwarning("Input Error", "Invalid Year format. Use a 4-digit year (e.g., 2023).")
            return False

        if degree_program == "Select":
            messagebox.showwarning("Input Error", "Please select a degree program!")
            return False

        if not mobile:
            messagebox.showwarning("Input Error", "Mobile Number is required.")
            return False
        if not self.validate_contact_number(mobile):
            messagebox.showwarning("Input Error", "Invalid Mobile Number format. Use 03XX-XXXXXXX.")
            return False

        if not self.validate_cnic(cnic):
            messagebox.showwarning("Input Error", "Invalid CNIC format. Use XXXXX-XXXXXXX-X.")
            return False

        if blood_group == "Select":
            messagebox.showwarning("Input Error", "Please select a blood group!")
            return False

        if not self.validate_name(guardian_name, "Guardian/Father Name"):
            return False

        if not guardian_mobile:
            messagebox.showwarning("Input Error", "Guardian Mobile Number is required.")
            return False
        if not self.validate_contact_number(guardian_mobile):
            messagebox.showwarning("Input Error", "Invalid Guardian Mobile Number format. Use 03XX-XXXXXXX.")
            return False

        return True

    def validate_contact_number(self, number):
        pattern = r'^03\d{2}-\d{7}$|^03\d{9}$'
        return re.match(pattern, number)

    def validate_year(self, year):
        pattern = r'^\d{4}$'
        return re.match(pattern, year)

    def validate_cnic(self, cnic):
        pattern = r'^\d{5}-\d{7}-\d{1}$|^\d{13}$'
        return re.match(pattern, cnic)

    def validate_roll_number(self, roll_number):
        pattern = r'^\d{2}[Pp]-\d{4}$'
        return re.match(pattern, roll_number)

    def validate_name(self, name, field_name):
        if not all(char.isalpha() or char.isspace() for char in name):
            messagebox.showwarning("Input Error", f"{field_name} should contain only alphabets.")
            return False
        return True