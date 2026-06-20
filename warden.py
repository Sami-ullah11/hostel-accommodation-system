import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from database import Database

class Warden:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.prompt_password()

    def prompt_password(self):
        def check_password():
            password = entry_password.get()
            if password == "123":
                self.display_warden_options()
            else:
                messagebox.showerror("Error", "Incorrect password")

        window = tk.Toplevel(self.root)
        window.geometry("650x400+600+300")
        window.title("Hostel Warden")

        # Warden Information
        warden_info = {
            "Name": "Miraj Ahmad",
            "Position": "Hostel Warden",
            "Email": "miraj@nu.edu.com"
        }

        tk.Label(window, text=f"Name: {warden_info['Name']}").pack()
        tk.Label(window, text=f"Position: {warden_info['Position']}").pack()
        tk.Label(window, text=f"Email: {warden_info['Email']}").pack()

        # Password Prompt
        tk.Label(window, text="Enter Password:").pack()
        entry_password = tk.Entry(window, show="*")
        entry_password.pack()
        tk.Button(window, text="Submit", command=check_password).pack()

    def display_warden_options(self):
        window = tk.Toplevel(self.root)
        window.geometry("650x400+600+300")
        window.title("Warden Options")

        button_frame = tk.Frame(window)
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Display Students Information", command=self.display_all_students).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Display Fees and Fines Information", command=self.display_fees_fines_info).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Display Rooms Information", command=self.display_rooms_info).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Display Electricity Readings", command=self.display_electricity_readings).pack(fill=tk.X, pady=5)

        tk.Button(button_frame, text="Fine a Student", command=self.fine_student).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Remove a Student", command=self.remove_student).pack(fill=tk.X, pady=5)
        tk.Button(button_frame, text="Remark Complaints", command=self.remark_complaints).pack(fill=tk.X, pady=5)

    def display_all_students(self):
        window = tk.Toplevel(self.root)
        window.title("All Students Information")

        filter_frame = tk.Frame(window)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by Degree Program:").pack(side=tk.LEFT, padx=5)
        degree_program_filter = ttk.Combobox(filter_frame, values=["All", "BS(CS)", "BS(SE)", "BS(EE)"], state="readonly")
        degree_program_filter.set("All")
        degree_program_filter.pack(side=tk.LEFT, padx=5)

        def apply_filters():
            degree_program = degree_program_filter.get()

            query = '''
            SELECT s.id, s.name, s.roll_number, s.email, s.mobile, s.room, r.floor, s.degree_program, s.room_status
            FROM students s
            JOIN rooms r ON s.room = r.room_number
            WHERE 1=1
            '''
            params = []

            if degree_program != "All":
                query += " AND s.degree_program = ?"
                params.append(degree_program)

            students = self.db.fetch_query(query, params)
            for row in tree.get_children():
                tree.delete(row)
            for student in students:
                tree.insert("", "end", values=student)

        tk.Button(filter_frame, text="Apply Filters", command=apply_filters).pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(window, columns=("ID", "Name", "Roll Number", "Email", "Mobile", "Room", "Floor", "Degree Program", "Room Status"), show='headings')
        tree.heading("ID", text="ID")
        tree.heading("Name", text="Name")
        tree.heading("Roll Number", text="Roll Number")
        tree.heading("Email", text="Email")
        tree.heading("Mobile", text="Mobile")
        tree.heading("Room", text="Room")
        tree.heading("Floor", text="Floor")
        tree.heading("Degree Program", text="Degree Program")
        tree.heading("Room Status", text="Room Status")

        students = self.db.fetch_query("SELECT s.id, s.name, s.roll_number, s.email, s.mobile, s.room, r.floor, s.degree_program, s.room_status FROM students s JOIN rooms r ON s.room = r.room_number")
        for student in students:
            tree.insert("", "end", values=student)

        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def display_fees_fines_info(self):
        window = tk.Toplevel(self.root)
        window.title("Fees and Fines Information")

        filter_frame = tk.Frame(window)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by:").pack(side=tk.LEFT, padx=5)
        filter_mode = ttk.Combobox(filter_frame, values=["Fee Status", "Fine Status"], state="readonly")
        filter_mode.set("Fee Status")
        filter_mode.pack(side=tk.LEFT, padx=5)

        tk.Label(filter_frame, text="Status:").pack(side=tk.LEFT, padx=5)
        status_filter = ttk.Combobox(filter_frame, values=["All", "Paid", "Unpaid"], state="readonly")
        status_filter.set("All")
        status_filter.pack(side=tk.LEFT, padx=5)

        def apply_filters():
            mode = filter_mode.get()
            status = status_filter.get()

            if mode == "Fee Status":
                columns = ("Roll Number", "Name", "Fee Status", "Fee Amount", "Fee Date")
                query = '''
                SELECT roll_number, name, fee_status, fee_amount, fee_date
                FROM fees
                WHERE 1=1
                '''
                if status != "All":
                    query += " AND fee_status = ?"
                    params = [status]
                else:
                    params = []
            else:
                columns = ("Roll Number", "Name", "Fine Status", "Fine Amount", "Fine Date", "Fine Remarks")
                query = '''
                SELECT roll_number, name, fine_status, fine_amount, fine_date, fine_remarks
                FROM fees
                WHERE 1=1
                '''
                if status != "All":
                    query += " AND fine_status = ?"
                    params = [status]
                else:
                    params = []

            fees_fines = self.db.fetch_query(query, params)
            for row in tree.get_children():
                tree.delete(row)
            for fee_fine in fees_fines:
                tree.insert("", "end", values=fee_fine)

            tree["columns"] = columns
            for col in columns:
                tree.heading(col, text=col)

        tk.Button(filter_frame, text="Apply Filters", command=apply_filters).pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(window, show='headings')
        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def display_rooms_info(self):
        window = tk.Toplevel(self.root)
        window.title("Rooms Information")

        filter_frame = tk.Frame(window)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by Room Number:").pack(side=tk.LEFT, padx=5)
        room_number_filter = tk.Entry(filter_frame)
        room_number_filter.pack(side=tk.LEFT, padx=5)

        tk.Label(filter_frame, text="Filter by Floor:").pack(side=tk.LEFT, padx=5)
        floor_filter = tk.Entry(filter_frame)
        floor_filter.pack(side=tk.LEFT, padx=5)

        def apply_filters():
            room_number = room_number_filter.get()
            floor = floor_filter.get()

            query = '''
            SELECT room_number, floor, beds, reserved_beds, reserved_for_warden
            FROM rooms
            WHERE 1=1
            '''
            params = []

            if room_number:
                query += " AND room_number LIKE ?"
                params.append(f"%{room_number}%")
            if floor:
                query += " AND floor LIKE ?"
                params.append(f"%{floor}%")

            rooms = self.db.fetch_query(query, params)
            for row in tree.get_children():
                tree.delete(row)
            for room in rooms:
                tree.insert("", "end", values=room)

        tk.Button(filter_frame, text="Apply Filters", command=apply_filters).pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(window, columns=("Room Number", "Floor", "Beds", "Reserved Beds", "Reserved for Warden"), show='headings')
        tree.heading("Room Number", text="Room Number")
        tree.heading("Floor", text="Floor")
        tree.heading("Beds", text="Beds")
        tree.heading("Reserved Beds", text="Reserved Beds")
        tree.heading("Reserved for Warden", text="Reserved for Warden")

        rooms = self.db.fetch_query("SELECT room_number, floor, beds, reserved_beds, reserved_for_warden FROM rooms")
        for room in rooms:
            tree.insert("", "end", values=room)

        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def display_electricity_readings(self):
        window = tk.Toplevel(self.root)
        window.title("Electricity Readings")

        filter_frame = tk.Frame(window)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by Bill Status:").pack(side=tk.LEFT, padx=5)
        bill_status_filter = ttk.Combobox(filter_frame, values=["All", "Paid", "Unpaid"], state="readonly")
        bill_status_filter.set("All")
        bill_status_filter.pack(side=tk.LEFT, padx=5)

        def apply_filters():
            bill_status = bill_status_filter.get()

            query = '''
            SELECT meter_id, room_number, initial_reading, revised_reading, bill, bill_status
            FROM electricity_readings
            WHERE 1=1
            '''
            params = []

            if bill_status != "All":
                query += " AND bill_status = ?"
                params.append(bill_status)

            readings = self.db.fetch_query(query, params)
            for row in tree.get_children():
                tree.delete(row)
            for reading in readings:
                tree.insert("", "end", values=reading)

        tk.Button(filter_frame, text="Apply Filters", command=apply_filters).pack(side=tk.LEFT, padx=5)

        tree = ttk.Treeview(window, columns=("Meter ID", "Room Number", "Initial Reading", "Revised Reading", "Bill", "Bill Status"), show='headings')
        tree.heading("Meter ID", text="Meter ID")
        tree.heading("Room Number", text="Room Number")
        tree.heading("Initial Reading", text="Initial Reading")
        tree.heading("Revised Reading", text="Revised Reading")
        tree.heading("Bill", text="Bill")
        tree.heading("Bill Status", text="Bill Status")

        readings = self.db.fetch_query("SELECT meter_id, room_number, initial_reading, revised_reading, bill, bill_status FROM electricity_readings")
        for reading in readings:
            tree.insert("", "end", values=reading)

        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def fine_student(self):
        def fetch_student_info():
            roll_number = entry_roll_number.get()
            student = self.db.fetch_query("SELECT * FROM students WHERE roll_number=?", (roll_number,))
            fee_info = self.db.fetch_query("SELECT * FROM fees WHERE roll_number=?", (roll_number,))
            if not student or not fee_info:
                messagebox.showerror("Error", "Roll number not found")
                return

            student = student[0]
            fee_info = fee_info[0]
            student_info = f"""
            Name: {student[1]}
            Roll Number: {student[2]}
            Email: {student[16]}
            Mobile: {student[6]}
            Room: {student[11]}
            Bed: {student[12]}
            Degree Program: {student[5]}
            """
            label_student_info.config(text=student_info)
            frame_student_info.pack()

        def add_fine():
            roll_number = entry_roll_number.get()
            fine_amount = entry_fine_amount.get()
            fine_remarks = entry_fine_remarks.get()
            fine_date = entry_fine_date.get()

            if not fine_amount or not fine_remarks or not fine_date:
                messagebox.showerror("Error", "Fine amount, remarks, and date cannot be empty")
                return

            try:
                fine_amount = float(fine_amount)
            except ValueError:
                messagebox.showerror("Error", "Fine amount must be a number")
                return

            self.db.execute_query('''
                UPDATE fees 
                SET fine_status='Unpaid', fine_amount=?, fine_remarks=?, fine_date=? 
                WHERE roll_number=?
            ''', (fine_amount, fine_remarks, fine_date, roll_number))
            messagebox.showinfo("Success", "Fine added successfully")
            window.destroy()

        window = tk.Toplevel(self.root)
        window.geometry("650x400+600+300")
        window.title("Fine a Student")

        tk.Label(window, text="Enter Student Roll Number:").pack()
        entry_roll_number = tk.Entry(window)
        entry_roll_number.pack()
        tk.Button(window, text="Fetch Student Info", command=fetch_student_info).pack()

        frame_student_info = tk.Frame(window)
        frame_student_info.pack_forget()
        label_student_info = tk.Label(frame_student_info, text="", justify=tk.LEFT)
        label_student_info.pack()

        tk.Label(frame_student_info, text="Enter Fine Amount:").pack()
        entry_fine_amount = tk.Entry(frame_student_info)
        entry_fine_amount.pack()
        tk.Label(frame_student_info, text="Enter Fine Remarks:").pack()
        entry_fine_remarks = tk.Entry(frame_student_info)
        entry_fine_remarks.pack()
        tk.Label(frame_student_info, text="Enter Fine Date (YYYY-MM-DD):").pack()
        entry_fine_date = tk.Entry(frame_student_info)
        entry_fine_date.pack()
        tk.Button(frame_student_info, text="Add Fine", command=add_fine).pack()

    def remove_student(self):
        def fetch_student_info():
            roll_number = entry_roll_number.get()
            student = self.db.fetch_query("SELECT * FROM students WHERE roll_number=?", (roll_number,))
            if not student:
                messagebox.showerror("Error", "Roll number not found")
                return

            student = student[0]
            student_info = f"""
            Name: {student[1]}
            Roll Number: {student[2]}
            Email: {student[16]}
            Mobile: {student[6]}
            Room: {student[11]}
            Bed: {student[12]}
            Degree Program: {student[5]}
            """
            label_student_info.config(text=student_info)
            frame_student_info.pack()

        def confirm_remove():
            roll_number = entry_roll_number.get()
            student = self.db.fetch_query("SELECT room, bed FROM students WHERE roll_number=?", (roll_number,))
            if not student:
                messagebox.showerror("Error", "Roll number not found")
                return

            room_number, bed_number = student[0]
            self.db.execute_query("DELETE FROM students WHERE roll_number=?", (roll_number,))
            self.db.execute_query("DELETE FROM fees WHERE roll_number=?", (roll_number,))
            self.db.execute_query("UPDATE rooms SET reserved_beds = reserved_beds - 1 WHERE room_number=?", (room_number,))
            messagebox.showinfo("Success", "Student removed successfully")
            window.destroy()

        window = tk.Toplevel(self.root)
        window.geometry("650x400+600+300")
        window.title("Remove a Student")

        tk.Label(window, text="Enter Student Roll Number:").pack()
        entry_roll_number = tk.Entry(window)
        entry_roll_number.pack()
        tk.Button(window, text="Fetch Student Info", command=fetch_student_info).pack()

        frame_student_info = tk.Frame(window)
        frame_student_info.pack_forget()
        label_student_info = tk.Label(frame_student_info, text="", justify=tk.LEFT)
        label_student_info.pack()
        tk.Button(frame_student_info, text="Confirm Remove", command=confirm_remove).pack()

    def remark_complaints(self):
        def update_complaint_status(status):
            selected_item = tree.selection()
            if not selected_item:
                messagebox.showerror("Error", "No complaint selected")
                return

            complaint_id = tree.item(selected_item, "values")[0]
            self.db.execute_query("UPDATE complaints SET remarks=? WHERE id=?", (status, complaint_id))
            messagebox.showinfo("Success", f"Complaint marked as {status}")
            window.destroy()

        window = tk.Toplevel(self.root)
        window.title("Remark Complaints")

        tree = ttk.Treeview(window, columns=("ID", "Roll Number", "Name", "Complaint", "Remarks"), show='headings')
        tree.heading("ID", text="ID")
        tree.heading("Roll Number", text="Roll Number")
        tree.heading("Name", text="Name")
        tree.heading("Complaint", text="Complaint")
        tree.heading("Remarks", text="Remarks")

        complaints = self.db.fetch_query("SELECT id, roll_number, name, complaint, remarks FROM complaints")
        for complaint in complaints:
            tree.insert("", "end", values=complaint)

        tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        tk.Button(window, text="Mark as Done", command=lambda: update_complaint_status("Done")).pack(side=tk.LEFT, padx=10, pady=10)
        tk.Button(window, text="Mark as Rejected", command=lambda: update_complaint_status("Rejected")).pack(side=tk.RIGHT, padx=10, pady=10)
