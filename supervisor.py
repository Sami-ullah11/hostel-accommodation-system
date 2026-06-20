from tkinter import messagebox
import tkinter as tk
from tkinter import ttk
from database import Database

class Supervisor:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.prompt_password()

    def prompt_password(self):
        def check_password():
            password = entry_password.get()
            if password == "123":
                self.display_supervisor_options()
            else:
                messagebox.showerror("Error", "Incorrect password")

        window = tk.Toplevel(self.root)
        window.title("Hostel Supervisor")

        # Supervisor Information
        supervisor_info = {
            "Name": "Zulifqar",
            "Position": "Hostel Supervisor",
            "Email": "zulifqar@nu.edu.com"
        }

        tk.Label(window, text=f"Name: {supervisor_info['Name']}").pack()
        tk.Label(window, text=f"Position: {supervisor_info['Position']}").pack()
        tk.Label(window, text=f"Email: {supervisor_info['Email']}").pack()

        # Password Prompt
        tk.Label(window, text="Enter Password:").pack()
        entry_password = tk.Entry(window, show="*")
        window.geometry("550x300+500+200")

        entry_password.pack()
        tk.Button(window, text="Submit", command=check_password).pack()

    def display_supervisor_options(self):
        window = tk.Toplevel(self.root)
        window.geometry("550x300+500+200")
        window.title("Supervisor Options")

        tk.Button(window, text="Add Meter", command=self.add_meter).pack()
        tk.Button(window, text="Record Initial Reading", command=self.record_initial_reading).pack()
        tk.Button(window, text="Update Reading and Calculate Bill", command=self.update_reading_and_calculate_bill).pack()

    def add_meter(self):
        def save_meter():
            room_number = entry_room.get()
            room_exists = self.db.fetch_query("SELECT * FROM rooms WHERE room_number=?", (room_number,))
            if not room_exists:
                messagebox.showerror("Error", "Room number not found in the rooms table.")
                return

            meter_id = f"NU{room_number}"
            students = self.db.fetch_query("SELECT COUNT(*) FROM students WHERE room=?", (room_number,))
            if students:
                num_students = students[0][0]
                self.db.execute_query("INSERT INTO electricity_readings (meter_id, room_number, num_students, initial_reading, revised_reading, bill, bill_status) VALUES (?, ?, ?, ?, ?, ?, ?)", (meter_id, room_number, num_students, 0, 0, 0, 'Unpaid'))
                messagebox.showinfo("Success", f"Meter added with ID {meter_id}")
            else:
                messagebox.showerror("Error", "Room number not found in the students table.")

        window = tk.Toplevel(self.root)
        window.geometry("550x300+500+200")
        window.title("Add Meter")

        tk.Label(window, text="Enter Room Number:").pack()
        entry_room = tk.Entry(window)
        entry_room.pack()
        tk.Button(window, text="Save", command=save_meter).pack()

    def record_initial_reading(self):
        def check_meter():
            room_number = entry_room.get()
            room_exists = self.db.fetch_query("SELECT * FROM rooms WHERE room_number=?", (room_number,))
            if not room_exists:
                messagebox.showerror("Error", "Room number not found in the rooms table.")
                return

            meter = self.db.fetch_query("SELECT * FROM electricity_readings WHERE room_number=?", (room_number,))
            if not meter:
                response = messagebox.askyesno("No Meter Found", "No meter found for this room. Would you like to add a meter?")
                if response:
                    self.add_meter()
                else:
                    messagebox.showinfo("Info", "Please enter a valid room number with a meter.")
            else:
                save_initial_reading()

        def save_initial_reading():
            room_number = entry_room.get()
            window.geometry("550x300+500+200")
            initial_reading = entry_initial_reading.get()
            if not initial_reading.isdigit():
                messagebox.showerror("Error", "Please enter a valid initial reading.")
                return
            self.db.execute_query("UPDATE electricity_readings SET initial_reading=?, revised_reading=? WHERE room_number=?", (initial_reading, initial_reading, room_number))
            messagebox.showinfo("Success", "Initial electricity reading recorded")

        window = tk.Toplevel(self.root)
        window.title("Record Initial Reading")

        tk.Label(window, text="Enter Room Number:").pack()
        entry_room = tk.Entry(window)
        window.geometry("550x300+500+200")
        entry_room.pack()
        tk.Label(window, text="Enter Initial Electricity Reading:").pack()
        entry_initial_reading = tk.Entry(window)
        entry_initial_reading.pack()
        tk.Button(window, text="Save", command=check_meter).pack()

    def update_reading_and_calculate_bill(self):
        def check_meter():
            room_number = entry_room.get()
            room_exists = self.db.fetch_query("SELECT * FROM rooms WHERE room_number=?", (room_number,))
            if not room_exists:
                messagebox.showerror("Error", "Room number not found in the rooms table.")
                return

            meter = self.db.fetch_query("SELECT * FROM electricity_readings WHERE room_number=?", (room_number,))
            if not meter:
                response = messagebox.askyesno("No Meter Found", "No meter found for this room. Would you like to add a meter?")
                if response:
                    self.add_meter()
                else:
                    messagebox.showinfo("Info", "Please enter a valid room number with a meter.")
            else:
                save_updated_reading()

        def save_updated_reading():
            
            room_number = entry_room.get()
            window.geometry("550x300+500+200")
            new_reading = entry_new_reading.get()
            if not new_reading.isdigit():
                messagebox.showerror("Error", "Please enter a valid new reading.")
                return
            initial_reading = self.db.fetch_query("SELECT initial_reading FROM electricity_readings WHERE room_number=?", (room_number,))
            if initial_reading:
                initial_reading = initial_reading[0][0]
                bill = (int(new_reading) - initial_reading) * 5  # Assuming the rate is 5 per unit
                self.db.execute_query("UPDATE electricity_readings SET revised_reading=?, bill=? WHERE room_number=?", (new_reading, bill, room_number))
                messagebox.showinfo("Success", "Electricity reading updated and bill calculated")
            else:
                messagebox.showerror("Error", "Room number not found in the electricity readings table.")

        window = tk.Toplevel(self.root)
        window.geometry("550x300+500+200")
        window.title("Update Reading and Calculate Bill")

        tk.Label(window, text="Enter Room Number:").pack()
        entry_room = tk.Entry(window)
        entry_room.pack()
        tk.Label(window, text="Enter New Electricity Reading:").pack()
        entry_new_reading = tk.Entry(window)
        entry_new_reading.pack()
        tk.Button(window, text="Save", command=check_meter).pack()