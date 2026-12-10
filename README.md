# Hostel Management System (Python + MySQL)

A university Database Systems course project implementing a hostel entry/exit and service-management application with a Tkinter graphical interface and a separate command-line version. MySQL is used for persistent records.

## Project overview

The application provides workflows for hostel residents, day scholars and an administrator:

- **Hostel residents:** registration (authorized using admin credentials), login using a generated user ID and password, entry/exit count updates, laundry requests and complaints.
- **Day scholars:** registration using roll number, name and department; lookup by roll number; campus entry/exit count updates.
- **Administrator:** view laundry requests, user complaints, day-scholar records and hostel-resident records.
- **Laundry:** record garment category, item count, entry date, pickup date and an optional complaint.

The repository contains two separate program entry points:
- `GUI.py` — Tkinter desktop interface.
- `hostelmanagement.py` — command-line implementation.

## Technology

- Python
- MySQL
- `mysql-connector-python`
- Tkinter (Python standard library)

## Repository contents

```text
Hostel-Management-System-DBMS/
├── GUI.py
├── hostelmanagement.py
├── requirements.txt
├── .gitignore
├── .env.example
├── README.md
├── docs/
│   └── PROJECT-NOTES.md
└── screenshots/
    └── README.md
```

## Setup

1. Install Python 3.10 or later.
2. Install and start MySQL Server.
3. Create a MySQL database named `hostel`.
4. Create the tables expected by the application. The original submission archive did not include a schema or SQL dump, so this repository does **not** claim to provide a verified database initialization script. See [`docs/PROJECT-NOTES.md`](docs/PROJECT-NOTES.md) for the SQL operations and fields referenced by the code.
5. Install Python dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

6. Configure MySQL connection details in the source files before running. The original project uses local connection settings; replace them with your own local development values. Do not use production credentials.

## Run

Launch the GUI:

```bash
python GUI.py
```

Run the CLI version:

```bash
python hostelmanagement.py
```

The GUI and CLI are separate implementations; they are not launched from a shared application controller.

## Important implementation notes

This is an academic course project, not a production-ready hostel management system. The submitted source has known limitations, including hardcoded local database/admin settings, plaintext password storage, weak generated passwords, day-scholar login based only on roll number, and incomplete GUI admin-menu handling. The CLI also references a `quick_sort` function that is not defined in the submitted file.

The project should be treated as a demonstration of database-backed CRUD-style workflows and a desktop interface. It has not been represented as security-audited or deployment-ready.

## Academic context and attribution

A fourth-semester Database Systems course project. The user has described it as a group project with one teammate. Confirm the teammate's preferred name and exact contribution before adding individual contribution claims.

