import tkinter as tk
from tkinter import messagebox
from database import Database

class Student:
    def __init__(self, root):
        self.db = Database()
        self.root = root

    def view_all_students(self):
        window = tk.Toplevel(self.root)
        window.title("All Students")
        students = self.db.fetch_query("SELECT * FROM students")
        for student in students:
            tk.Label(window, text=student).pack()

    def view_student(self):
        def search_student():
            student_id = entry_id.get()
            student = self.db.fetch_query("SELECT * FROM students WHERE id=?", (student_id,))
            if student:
                tk.Label(window, text=student).pack()
            else:
                messagebox.showerror("Error", "Student not found")
        window = tk.Toplevel(self.root)
        window.title("View Student")
        tk.Label(window, text="Enter Student ID:").pack()
        entry_id = tk.Entry(window)
        entry_id.pack()
        tk.Button(window, text="Search", command=search_student).pack()