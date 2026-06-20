import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
from database import Database

class Security:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.prompt_pin()

    def prompt_pin(self):
        def check_pin():
            pin = entry_pin.get()
            if pin == "123":
                self.display_all_students(window)
            else:
                messagebox.showerror("Error", "Incorrect PIN")

        window = tk.Toplevel(self.root)
        window.geometry("550x300+500+200")
        window.title("Security Check")
        tk.Label(window, text="Enter PIN:").pack()
        entry_pin = tk.Entry(window, show="*")
        entry_pin.pack()
        tk.Button(window, text="Submit", command=check_pin).pack()

    def display_all_students(self, window=None):
        if window:
            window.destroy()
        window = tk.Toplevel(self.root)
        window.title("All Students Information")

        filter_frame = tk.Frame(window)
        filter_frame.pack(padx=10, pady=10)

        tk.Label(filter_frame, text="Filter by:").grid(row=0, column=0, padx=5, pady=5)
        self.filter_combobox = ttk.Combobox(filter_frame, values=["Select", "Fee Status", "Degree Program"], state="readonly", width=15)
        self.filter_combobox.grid(row=0, column=1, padx=5, pady=5)
        self.filter_combobox.current(0)

        self.filter_value_combobox = ttk.Combobox(filter_frame, state="readonly", width=15)
        self.filter_value_combobox.grid(row=0, column=2, padx=5, pady=5)

        tk.Button(filter_frame, text="Apply Filter", command=self.filter_students).grid(row=0, column=3, padx=5, pady=5)

        self.filter_combobox.bind("<<ComboboxSelected>>", self.update_filter_values)

        search_frame = tk.Frame(window)
        search_frame.pack(padx=10, pady=10)

        tk.Label(search_frame, text="Search by Roll Number:").grid(row=0, column=0, padx=5, pady=5)
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.grid(row=0, column=1, padx=5, pady=5)
        tk.Button(search_frame, text="Search", command=self.search_student).grid(row=0, column=2, padx=5, pady=5)

        self.tree = ttk.Treeview(window, columns=("Roll Number", "Name", "Degree Program", "Fee Status", "Room Number", "Room Location"), show='headings')
        self.tree.heading("Roll Number", text="Roll Number")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Degree Program", text="Degree Program")
        self.tree.heading("Fee Status", text="Fee Status")
        self.tree.heading("Room Number", text="Room Number")
        self.tree.heading("Room Location", text="Room Location")

        self.tree.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(window, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        self.load_students()

    def load_students(self):
        query = '''
        SELECT s.roll_number, s.name, s.degree_program, f.fee_status, 
               s.room, 'Floor ' || r.floor || ' (Bed ' || s.bed || ')' AS room_location
        FROM students s
        JOIN fees f ON s.roll_number = f.roll_number
        JOIN rooms r ON s.room = r.room_number
        '''
        students = self.db.fetch_query(query)
        for student in students:
            self.tree.insert("", "end", values=student)

    def update_filter_values(self, event):
        filter_type = self.filter_combobox.get()
        if filter_type == "Fee Status":
            self.filter_value_combobox.config(values=["All", "Paid", "Unpaid"])
        elif filter_type == "Degree Program":
            self.filter_value_combobox.config(values=["All", "BS(CS)", "BS(SE)", "BS(EE)"])
        else:
            self.filter_value_combobox.config(values=[])
        self.filter_value_combobox.current(0)

    def filter_students(self):
        filter_type = self.filter_combobox.get()
        filter_value = self.filter_value_combobox.get()

        query = '''
        SELECT s.roll_number, s.name, s.degree_program, f.fee_status, 
               s.room, 'Floor ' || r.floor || ' (Bed ' || s.bed || ')' AS room_location
        FROM students s
        JOIN fees f ON s.roll_number = f.roll_number
        JOIN rooms r ON s.room = r.room_number
        WHERE 1=1
        '''
        params = []

        if filter_type == "Fee Status" and filter_value != "All":
            query += " AND f.fee_status = ?"
            params.append(filter_value)
        elif filter_type == "Degree Program" and filter_value != "All":
            query += " AND s.degree_program = ?"
            params.append(filter_value)

        self.tree.delete(*self.tree.get_children())
        students = self.db.fetch_query(query, tuple(params))
        for student in students:
            self.tree.insert("", "end", values=student)

    def search_student(self):
        roll_number = self.search_entry.get()
        query = '''
        SELECT s.roll_number, s.name, s.degree_program, f.fee_status, 
               s.room, 'Floor ' || r.floor || ' (Bed ' || s.bed || ')' AS room_location
        FROM students s
        JOIN fees f ON s.roll_number = f.roll_number
        JOIN rooms r ON s.room = r.room_number
        WHERE s.roll_number = ?
        '''
        student = self.db.fetch_query(query, (roll_number,))
        self.tree.delete(*self.tree.get_children())
        if student:
            for s in student:
                self.tree.insert("", "end", values=s)
        else:
            messagebox.showinfo("Info", "No student found with the given roll number")