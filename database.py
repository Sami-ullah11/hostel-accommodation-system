import sqlite3

class Database:
    def __init__(self):
        self.conn = sqlite3.connect('hostel_accoumudation.db')
        self.c = self.conn.cursor()
        self.setup_database()
        self.setup_rooms()
        self.prepopulate_students()
        self.prepopulate_fees()
        self.prepopulate_electricity_readings()
        self.update_reserved_beds()
        self.conn.commit()

    def setup_database(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS students (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT,
                            roll_number TEXT UNIQUE,
                            year TEXT,
                            semester TEXT,
                            degree_program TEXT,
                            mobile TEXT,
                            cnic TEXT,
                            blood_group TEXT,
                            postal_address TEXT,
                            medical_conditions TEXT,
                            room TEXT,
                            bed INTEGER,
                            guardian_name TEXT,
                            guardian_mobile TEXT,
                            guardian_alt_mobile TEXT,
                            email TEXT,
                            room_status TEXT DEFAULT 'Pending'
                        )''')
        self.c.execute('''CREATE TABLE IF NOT EXISTS rooms (
                            room_number INTEGER PRIMARY KEY,
                            floor INTEGER,
                            beds INTEGER,
                            reserved_beds INTEGER DEFAULT 0,
                            reserved_for_warden INTEGER DEFAULT 0
                        )''')
        self.c.execute('''CREATE TABLE IF NOT EXISTS electricity_readings(
                            meter_id TEXT PRIMARY KEY,
                            room_number INTEGER,
                            num_students INTEGER,
                            initial_reading INTEGER,
                            revised_reading INTEGER,
                            bill REAL,
                            bill_status TEXT DEFAULT 'Unpaid',
                            FOREIGN KEY(room_number) REFERENCES rooms(room_number)
                        )''')
        self.c.execute('''CREATE TABLE IF NOT EXISTS fees (
                            roll_number TEXT PRIMARY KEY,
                            name TEXT,
                            email TEXT,
                            mobile TEXT,
                            room TEXT,
                            bed INTEGER,
                            fee_status TEXT DEFAULT 'Unpaid',
                            fee_amount REAL DEFAULT 0.0,
                            fee_date TEXT DEFAULT 'None',
                            fine_status TEXT DEFAULT 'None',
                            fine_amount REAL DEFAULT 0.0,
                            fine_date TEXT DEFAULT 'None',
                            fine_remarks TEXT DEFAULT 'None',
                            FOREIGN KEY(roll_number) REFERENCES students(roll_number)
                        )''')
        self.c.execute('''CREATE TABLE IF NOT EXISTS complaints (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            roll_number TEXT,
                            name TEXT,
                            complaint TEXT,
                            remarks TEXT DEFAULT 'Pending',
                            FOREIGN KEY(roll_number) REFERENCES students(roll_number)
                        )''')
        self.conn.commit()

    def setup_rooms(self):
        rooms = [
            (101, 1, 4), (102, 1, 4), (103, 1, 4), (104, 1, 4), (105, 1, 4), (106, 1, 4), (107, 1, 4), (108, 1, 4), (109, 1, 4), (110, 1, 4), (111, 1, 4), (112, 1, 4), (113, 1, 5), (114, 1, 6),
            (201, 2, 4), (202, 2, 4), (203, 2, 4), (204, 2, 4), (205, 2, 4), (206, 2, 4), (207, 2, 4), (208, 2, 4), (209, 2, 4), (210, 2, 4), (211, 2, 4), (212, 2, 4), (213, 2, 5), (214, 2, 6),
            (301, 3, 4), (302, 3, 4), (303, 3, 4), (304, 3, 4), (305, 3, 4), (306, 3, 4), (307, 3, 4), (308, 3, 4), (309, 3, 4), (310, 3, 4), (311, 3, 4), (312, 3, 4), (313, 3, 5), (314, 3, 6)
        ]
        self.c.executemany("INSERT OR IGNORE INTO rooms (room_number, floor, beds, reserved_beds) VALUES (?, ?, ?, 0)", rooms)
        self.c.execute("UPDATE rooms SET reserved_for_warden = 1 WHERE room_number = 114")
        self.conn.commit()

    def prepopulate_students(self):
        students = [
            ('Shoaib', '22P-1001', '2022', 'Fall', 'BS(CS)', '0300-1234567', '12345-6789012-3', 'A+', '123 Main St', 'None', '101', 1, 'M Fazil', '0300-7654321', '0300-7654322', 'p221001@pwr.nu.edu.pk', 'Pending'),
            ('Ali', '22P-1002', '2022', 'Fall', 'BS(SE)', '0301-1234567', '12345-6789012-4', 'B+', '456 Elm St', 'None', '102', 1, 'M Murtaza', '0301-7654321', '0301-7654322', 'p221002@pwr.nu.edu.pk', 'Pending'),
            ('Hassan', '22P-1003', '2022', 'Fall', 'BS(EE)', '0302-1234567', '12345-6789012-5', 'O+', '789 Oak St', 'None', '103', 1, 'M Ahmad', '0302-7654321', '0302-7654322', 'p221003@pwr.nu.edu.pk', 'Pending'),
            ('Sami', '22P-1004', '2022', 'Fall', 'BS(CS)', '0303-1234567', '12345-6789012-6', 'AB+', '101 Pine St', 'None', '104', 1, 'M khan', '0303-7654321', '0303-7654322', 'p21004@pwr.nu.edu.pk', 'Pending'),
            ('Zeeshan', '22P-1005', '2022', 'Fall', 'BS(SE)', '0304-1234567', '12345-6789012-7', 'A-', '202 Maple St', 'None', '105', 1, 'Asad ali', '0304-7654321', '0304-7654322', 'p221005@pwr.nu.edu.pk', 'Pending')
        ]
        self.c.executemany('''
            INSERT OR IGNORE INTO students (
                name, roll_number, year, semester, degree_program, mobile, cnic,
                blood_group, postal_address, medical_conditions, room, bed,
                guardian_name, guardian_mobile, guardian_alt_mobile, email, room_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', students)
        self.conn.commit()
        
        self.c.execute("UPDATE sqlite_sequence SET seq = (SELECT MAX(id) FROM students) WHERE name = 'students'")
        self.conn.commit()

    def prepopulate_fees(self):
        fees = [
            ('22P-1001', 'Shoaib', 'p221001@pwr.nu.edu.pk', '0300-1234567', '101', 1, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None'),
            ('22P-1002', 'Ali', 'p221002@pwr.nu.edu.pk', '0301-1234567', '102', 1, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None'),
            ('22P-1003', 'Hassan', 'p221003@pwr.nu.edu.pk', '0302-1234567', '103', 1, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None'),
            ('22P-1004', 'Sami', 'p221004@pwr.nu.edu.pk', '0303-1234567', '104', 1, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None'),
            ('22P-1005', 'Zeeshan', 'p221005@pwr.nu.edu.pk', '0304-1234567', '105', 1, 'Unpaid', 0.0, 'None', 'None', 0.0, 'None', 'None')
        ]
        self.c.executemany('''
            INSERT OR IGNORE INTO fees (
                roll_number, name, email, mobile, room, bed, fee_status, fee_amount, fee_date, fine_status, fine_amount, fine_date, fine_remarks
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', fees)
        self.conn.commit()

    def prepopulate_electricity_readings(self):
        readings = [
            ('NU101', 101, 4, 100, 150, 500.0, 'Unpaid'),
            ('NU102', 102, 4, 200, 250, 600.0, 'Unpaid'),
            ('NU103', 103, 4, 300, 350, 700.0, 'Unpaid'),
            ('NU104', 104, 4, 400, 450, 800.0, 'Unpaid'),
            ('NU105', 105, 4, 500, 550, 900.0, 'Unpaid')
        ]
        self.c.executemany('''
            INSERT OR IGNORE INTO electricity_readings (
                meter_id, room_number, num_students, initial_reading, revised_reading, bill, bill_status
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', readings)
        self.conn.commit()

    def update_reserved_beds(self):
        self.c.execute("UPDATE rooms SET reserved_beds = 0")
        self.c.execute("SELECT room, COUNT(*) FROM students GROUP BY room")
        room_counts = self.c.fetchall()
        for room_number, count in room_counts:
            self.c.execute("UPDATE rooms SET reserved_beds = ? WHERE room_number = ?", (count, room_number))
        self.c.execute("UPDATE rooms SET reserved_beds = 4 WHERE room_number = 114")
        self.conn.commit()
        reserved_beds = self.c.execute("SELECT room_number, reserved_beds FROM rooms").fetchall()
        print("Reserved beds after update:", reserved_beds)
        
    def execute_query(self, query, params=()):
        self.c.execute(query, params)
        self.conn.commit()

    def fetch_query(self, query, params=()):
        self.c.execute(query, params)
        return self.c.fetchall()

    def close(self):
        self.conn.close()

# Initialize the database
db = Database()