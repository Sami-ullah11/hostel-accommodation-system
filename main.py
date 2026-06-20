import tkinter as tk
from tkinter import *
from student import *
from accounts import *
from administration import *
from security import *
from registration import *
from room import *
from warden import *
from supervisor import *
#hostel Accoumudation system class 
class HostelAccoumudationSystem:
    def __init__(self, root):
    #designing the window in black and purple
        self.root = root
        root.title("Hostel Accommodation System")
        root.config(bg="black")
        root.geometry("850x600+450+150")
        root.resizable(False, False)
        
        f = Frame(root, bg="purple", height=200, width=100)
        f.pack(fill="both", padx=0, pady=40)

        self.label = tk.Label(f, text="Hostel Accommodation System", font=("Bell MT", 30), fg="white", bg="purple")
        self.label.pack()
        #designing the buttons
        self.gate_view_button = tk.Button(root, text="Student Sigin in/up", command=self.student_registration, font=("Bell MT", 20), height=1, width=18, fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.gate_view_button.bind("<Enter>", self.on_enter)
        self.gate_view_button.bind("<Leave>", self.on_leave)
        self.gate_view_button.place(x=100, y=200)

        self.fee_update_button = tk.Button(root, text="Security", command=self.security, font=("Bell MT", 20), height=1, width=18, fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.fee_update_button.bind("<Enter>", self.on_enter)
        self.fee_update_button.bind("<Leave>", self.on_leave)
        self.fee_update_button.place(x=420, y=200)

        self.electricity_reading_button = tk.Button(root, text="Administration", command=self.administration, height=1, width=18, font=("Bell MT", 20), fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.electricity_reading_button.bind("<Enter>", self.on_enter)
        self.electricity_reading_button.bind("<Leave>", self.on_leave)
        self.electricity_reading_button.place(x=100, y=350)

        self.room_allocation_button = tk.Button(root, text="Accounts", command=self.accounts, height=1, width=18, font=("Bell MT", 20), fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.room_allocation_button.bind("<Enter>", self.on_enter)
        self.room_allocation_button.bind("<Leave>", self.on_leave)
        self.room_allocation_button.place(x=420, y=350)

        self.warden_button = tk.Button(root, text="Hostel Warden", command=self.hostel_warden, height=1, width=18, font=("Bell MT", 20), fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.warden_button.bind("<Enter>", self.on_enter)
        self.warden_button.bind("<Leave>", self.on_leave)
        self.warden_button.place(x=100, y=500)

        self.supervisor_button = tk.Button(root, text="Hostel Supervisor", command=self.hostel_supervisor, height=1, width=18, font=("Bell MT", 20), fg="white", bg="black", relief=GROOVE, borderwidth=5)
        self.supervisor_button.bind("<Enter>", self.on_enter)
        self.supervisor_button.bind("<Leave>", self.on_leave)
        self.supervisor_button.place(x=420, y=500)

    def on_enter(self, event):
        event.widget.config(bg="purple", fg="white")  # Hover effect

    def on_leave(self, event):
        event.widget.config(bg="black", fg="white")  # Original colors

    def student_registration(self):
        Registration(self.root)

    def accounts(self):
        Accounts(self.root)

    def administration(self):
        Administration(self.root)

    def room_information(self):
        Room(self.root)

    def security(self):
        Security(self.root)

    def hostel_warden(self):
        Warden(self.root)

    def hostel_supervisor(self):
        Supervisor(self.root)

#main method that will run at first
if __name__ == "__main__":
    root = tk.Tk()
    app = HostelAccoumudationSystem(root)
    # root.mainloop()