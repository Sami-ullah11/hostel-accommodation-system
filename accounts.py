from tkinter import messagebox
from tkinter import ttk
from database import Database
import tkinter as tk

class Accounts:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.prompt_login()

    def prompt_login(self):
        def check_login():
            username = entry_username.get()
            password = entry_password.get()
            if username == "account" and password == "123":
                self.display_students(window)
            else:
                messagebox.showerror("Error", "Incorrect username or password")

        window = tk.Toplevel(self.root)
        window.geometry("650x400+600+300")
        window.title("Accounts Login")
        tk.Label(window, text="Username:").pack()
        entry_username = tk.Entry(window)
        entry_username.pack()
        tk.Label(window, text="Password:").pack()
        entry_password = tk.Entry(window, show="*")
        entry_password.pack()
        tk.Button(window, text="Login", command=check_login).pack()

    def display_students(self, window=None):
        if window:
            window.destroy()
        window = tk.Toplevel(self.root)
        window.title("Students Fee and Fine Status")

        self.tree = ttk.Treeview(window, columns=("Roll Number", "Name", "Room Number", "Fee Status", "Fee Amount", "Fine Status", "Fine Amount", "Fine Remarks"), show='headings')
        self.tree.heading("Roll Number", text="Roll Number")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Room Number", text="Room Number")
        self.tree.heading("Fee Status", text="Fee Status")
        self.tree.heading("Fee Amount", text="Fee Amount")
        self.tree.heading("Fine Status", text="Fine Status")
        self.tree.heading("Fine Amount", text="Fine Amount")
        self.tree.heading("Fine Remarks", text="Fine Remarks")

        self.tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.load_students()

        control_frame = tk.Frame(window)
        control_frame.pack(pady=10)

        tk.Label(control_frame, text="Enter Roll Number:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_roll_number = tk.Entry(control_frame)
        self.entry_roll_number.grid(row=0, column=1, padx=5, pady=5)

        tk.Button(control_frame, text="Change Fee Status", command=lambda: self.change_fee_status(self.entry_roll_number.get(), window)).grid(row=0, column=2, padx=5, pady=5)
        tk.Button(control_frame, text="Change Fine Status", command=lambda: self.change_fine_status(self.entry_roll_number.get(), window)).grid(row=0, column=3, padx=5, pady=5)
        tk.Button(control_frame, text="Change Electricity Bill Status", command=lambda: self.display_electricity_readings(window)).grid(row=0, column=4, padx=5, pady=5)

        filter_frame = tk.Frame(window)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by Status:").grid(row=0, column=0, padx=5, pady=5)
        self.filter_var = tk.StringVar()
        self.filter_var.set("all")
        filter_options = ["all", "fee_paid", "fee_unpaid", "fine_paid", "fine_unpaid"]
        self.filter_menu = ttk.Combobox(filter_frame, textvariable=self.filter_var, values=filter_options, state="readonly")
        self.filter_menu.grid(row=0, column=1, padx=5, pady=5)
        self.filter_menu.bind("<<ComboboxSelected>>", self.apply_filter)

    def load_students(self):
        query = '''
        SELECT s.roll_number, s.name, s.room, f.fee_status, f.fee_amount, f.fine_status, f.fine_amount, f.fine_remarks
        FROM students s
        JOIN fees f ON s.roll_number = f.roll_number
        '''
        students = self.db.fetch_query(query)
        for student in students:
            self.tree.insert("", "end", values=student)

    def apply_filter(self, event=None):
        filter_value = self.filter_var.get()
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        query = '''
        SELECT s.roll_number, s.name, s.room, f.fee_status, f.fee_amount, f.fine_status, f.fine_amount, f.fine_remarks
        FROM students s
        JOIN fees f ON s.roll_number = f.roll_number
        '''
        students = self.db.fetch_query(query)
        for student in students:
            fee_status = student[3].lower()
            fine_status = student[5].lower()
            if (filter_value == "all" or 
                (filter_value == "fee_paid" and fee_status == "paid") or 
                (filter_value == "fee_unpaid" and fee_status == "unpaid") or 
                (filter_value == "fine_paid" and fine_status == "paid") or 
                (filter_value == "fine_unpaid" and fine_status == "unpaid")):
                self.tree.insert("", "end", values=student)

    def change_fee_status(self, roll_number, window):
        student = self.db.fetch_query("SELECT * FROM students WHERE roll_number=?", (roll_number,))
        fee_info = self.db.fetch_query("SELECT * FROM fees WHERE roll_number=?", (roll_number,))
        
        if not student or not fee_info:
            messagebox.showerror("Error", "Roll number not found")
            return
        
        student = student[0]
        fee_info = fee_info[0]
        
        update_window = tk.Toplevel(window)
        update_window.title(f"Change Fee Status for {roll_number}")
        
        tk.Label(update_window, text=f"Name: {student[1]}").pack()
        tk.Label(update_window, text=f"Email: {student[16]}").pack()
        tk.Label(update_window, text=f"Semester: {student[4]}").pack()
        tk.Label(update_window, text=f"Degree Program: {student[5]}").pack()
        tk.Label(update_window, text=f"Current Fee Status: {fee_info[6]}").pack()
        tk.Label(update_window, text=f"Current Fee Amount: {fee_info[7]}").pack()
        tk.Label(update_window, text=f"Current Fee Date: {fee_info[8]}").pack()
        
        tk.Label(update_window, text="Select New Fee Status:").pack()
        entry_fee_status = ttk.Combobox(update_window, values=["Paid", "Unpaid"], state="readonly")
        entry_fee_status.pack()
        tk.Label(update_window, text="Enter Fee Amount:").pack()
        entry_fee_amount = tk.Entry(update_window)
        entry_fee_amount.pack()
        tk.Label(update_window, text="Enter Fee Date (YYYY-MM-DD):").pack()
        entry_fee_date = tk.Entry(update_window)
        entry_fee_date.pack()
        
        tk.Button(update_window, text="Update", command=lambda: self.update_fee_status(roll_number, entry_fee_status.get(), entry_fee_amount.get(), entry_fee_date.get(), update_window)).pack()

    def change_fine_status(self, roll_number, window):
        student = self.db.fetch_query("SELECT * FROM students WHERE roll_number=?", (roll_number,))
        fee_info = self.db.fetch_query("SELECT * FROM fees WHERE roll_number=?", (roll_number,))
        
        if not student or not fee_info:
            messagebox.showerror("Error", "Roll number not found")
            return
        
        student = student[0]
        fee_info = fee_info[0]
        
        update_window = tk.Toplevel(window)
        update_window.geometry("550x300+500+200")

        update_window.title(f"Change Fine Status for {roll_number}")
        
        tk.Label(update_window, text=f"Name: {student[1]}").pack()
        tk.Label(update_window, text=f"Email: {student[16]}").pack()
        tk.Label(update_window, text=f"Semester: {student[4]}").pack()
        tk.Label(update_window, text=f"Degree Program: {student[5]}").pack()
        tk.Label(update_window, text=f"Current Fine Amount: {fee_info[10]}").pack()
        tk.Label(update_window, text=f"Current Fine Date: {fee_info[11]}").pack()
        
        tk.Label(update_window, text="Select New Fine Status:").pack()
        entry_fine_status = ttk.Combobox(update_window, values=["None", "Paid", "Unpaid"], state="readonly")
        entry_fine_status.pack()
        
        tk.Button(update_window, text="Update", command=lambda: self.update_fine_status(roll_number, entry_fine_status.get(), update_window)).pack()

    def display_electricity_readings(self, window):
        update_window = tk.Toplevel(window)
        update_window.title("Electricity Readings")
        
        self.electricity_tree = ttk.Treeview(update_window, columns=("Meter ID", "Room Number", "Reading", "Bill Status", "Bill Amount"), show='headings')
        self.electricity_tree.heading("Meter ID", text="Meter ID")
        self.electricity_tree.heading("Room Number", text="Room Number")
        self.electricity_tree.heading("Reading", text="Reading")
        self.electricity_tree.heading("Bill Status", text="Bill Status")
        self.electricity_tree.heading("Bill Amount", text="Bill Amount")

        self.electricity_tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(update_window, orient="vertical", command=self.electricity_tree.yview)
        self.electricity_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.load_electricity_readings()

        tk.Label(update_window, text="Enter Meter ID to Change Status:").pack()
        self.entry_meter_id = tk.Entry(update_window)
        self.entry_meter_id.pack()
        
        tk.Button(update_window, text="Update", command=lambda: self.update_electricity_bill_status(self.entry_meter_id.get(), update_window)).pack()

    def load_electricity_readings(self):
        query = '''
        SELECT meter_id, room_number, revised_reading, bill_status, bill
        FROM electricity_readings
        '''
        readings = self.db.fetch_query(query)
        for reading in readings:
            self.electricity_tree.insert("", "end", values=reading)

    def update_fee_status(self, roll_number, new_fee_status, new_fee_amount, new_fee_date, window):
        self.db.execute_query('''
            UPDATE fees 
            SET fee_status=?, fee_amount=?, fee_date=? 
            WHERE roll_number=?
        ''', (new_fee_status, new_fee_amount, new_fee_date, roll_number))
        
        if new_fee_status == "Paid":
            self.db.execute_query('''
                UPDATE students 
                SET room_status='Allotted' 
                WHERE roll_number=?
            ''', (roll_number,))
        
        messagebox.showinfo("Success", "Fee status updated")
        window.destroy()

    def update_fine_status(self, roll_number, new_fine_status, window):
        self.db.execute_query('''
            UPDATE fees 
            SET fine_status=? 
            WHERE roll_number=?
        ''', (new_fine_status, roll_number))
        messagebox.showinfo("Success", "Fine status updated")
        window.destroy()

    def update_electricity_bill_status(self, meter_id, window):
        electricity_info = self.db.fetch_query("SELECT * FROM electricity_readings WHERE meter_id=?", (meter_id,))
        
        if not electricity_info:
            messagebox.showerror("Error", "Meter ID not found")
            return
        
        self.db.execute_query('''
            UPDATE electricity_readings 
            SET bill_status='Paid', bill=0 
            WHERE meter_id=?
        ''', (meter_id,))
        
        messagebox.showinfo("Success", "Electricity bill status updated")
        window.destroy()
        self.display_electricity_readings(window)