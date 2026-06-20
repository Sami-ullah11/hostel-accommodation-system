import tkinter as tk
from database import Database

class Room:
    def __init__(self, root):
        self.db = Database()
        self.root = root
        self.room_information()

    def room_information(self):
        window = tk.Toplevel(self.root)
        window.title("Room Information")
        rooms = self.db.fetch_query("SELECT * FROM rooms")
        for room in rooms:
            status = "Reserved" if room[3] else "Available"
            tk.Label(window, text=f"Room {room[0]} (Floor {room[1]}, Beds {room[2]}): {status}").pack()