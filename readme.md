# Hostel Accommodation System

A desktop application for managing hostel operations — student registration, room allocation, fee/accounts tracking, security/gate logs, and administrative oversight — built with Python's Tkinter GUI toolkit and a local SQLite database.

## Features

- Student Registration — sign up/sign in students, capture personal and guardian details
- Room Allocation — view rooms, floors, bed availability and reservation status
- Accounts — fee tracking and account management
- Administration — administrative controls and oversight
- Security — gate/entry management
- Hostel Warden & Supervisor — role-based dashboards for staff

## Tech Stack

- Language: Python 3
- GUI: Tkinter (standard library)
- Database: SQLite3 (standard library)
- No external dependencies required.

## Project Structure


SCD_Project/
├── main.py            # Application entry point — launches the main menu
├── database.py        # Database setup, table creation, and pre-populated demo data
├── student.py          # Student data view/search
├── registration.py    # Student registration / sign-up flow
├── room.py             # Room and bed information
├── accounts.py         # Accounts module
├── administration.py  # Administration module
├── security.py         # Security/gate module
├── warden.py           # Hostel Warden dashboard
├── supervisor.py      # Hostel Supervisor dashboard
├── hostel_accoumudation.db   # SQLite database (pre-populated with demo data)
└── Project PPT.odp    # Project presentation slides


## Getting Started

### Prerequisites

- Python 3.8 or higher (Tkinter ships with most standard Python installs)

### Run the app

bash
git clone https://github.com/Sami-ullah11/hostel-accommodation-system.git
cd hostel-accommodation-system
python main.py


On first run, `database.py` automatically creates the required tables and pre-populates them with sample students, rooms, fees, and electricity readings, so the app is ready to explore immediately.

## Data Model

The system is designed around a real hostel student dataset. The `students` table captures fields such as:

- Identity: Name, Roll Number, Year, Semester, Degree Program
- Contact: Mobile, Postal Address, Email
- Personal: CNIC, Blood Group, Medical Conditions
- Guardian Info: Guardian Name, Guardian Mobile, Guardian Alternate Mobile
- Accommodation: Room, Bed, Room Status (Pending/Approved/etc.)

The rooms table tracks Room Number, Floor, total Beds, and Reserved Beds, and there are related tables for fees and electricity readings.

> Privacy note: The original spreadsheet used to design this schema contains real student personal data (names, CNIC numbers, contact details, etc.) and is intentionally not included in this repository. The SQLite database shipped here (`hostel_accoumudation.db`) is pre-populated with synthetic/demo records only, so the app is fully functional and explorable without exposing anyone's real information.

##  Note on Demo Credentials

The Accounts, Administration, Warden, and Supervisor modules currently use a hardcoded demo password (`123`) as a placeholder access gate. This is fine for coursework/demo purposes but should not be used as-is in any real deployment — replace with proper authentication (hashed passwords, environment-based secrets, etc.) before any production use.

## License

This project was built for academic purposes as part of a Software Construction & Development (SCD) course.
