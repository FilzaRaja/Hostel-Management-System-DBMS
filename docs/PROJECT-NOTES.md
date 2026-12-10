# Project notes and source review

## What the submitted code demonstrates

### GUI implementation (`GUI.py`)
- Builds a desktop interface using Tkinter and ttk.
- Connects to a local MySQL database.
- Supports hostel resident registration and login.
- Updates resident entry and exit counters.
- Records laundry requests with a calculated pickup date.
- Records user complaints.
- Registers day scholars and updates their campus entry/exit counters.
- Provides administrator views for laundry requests, complaints, day scholars and hostel residents.

### CLI implementation (`hostelmanagement.py`)
- Provides a text-menu version of resident, day-scholar, laundry, complaint and administrator workflows.
- Executes MySQL `SELECT`, `INSERT` and `UPDATE` statements.
- Maintains some in-memory lists, although the main persistence operations use MySQL.

## Database objects referenced by the code

The code expects a database named `hostel` and refers to these tables:

| Table | Fields explicitly referenced |
|---|---|
| `Users` | `id`, `name`, `password`, `enter_count`, `leave_count` |
| `DayScholars` | `roll_no`, `name`, `department`, `enter_count`, `leave_count` |
| `LaundryRequests` | `user_id`, `laundry_type`, `clothes_count`, `date_of_entry`, `pickup_date`, `complaints` |
| `Complaints` | `id`, `user_id`, `complaint` |

This is an inventory of fields visible in SQL statements, **not a verified database schema**. The ZIP did not contain a `.sql` file, database export or table-creation script for all four tables. The GUI creates a `dayscholars` table in lowercase but subsequently queries `DayScholars`; table-name case sensitivity depends on the MySQL environment. Verify and standardize this before attempting a fresh setup.

## Known limitations identified in the submitted source

1. **Credentials are embedded in source code.** The submitted files contain local MySQL and administrator credential literals. They are treated as dummy development values here, but should still be moved to environment-based configuration before public deployment.
2. **Passwords are stored and compared as plaintext.** This is not appropriate for a real authentication system.
3. **Weak password generation.** Resident passwords are random four-digit numeric strings, including possible leading-zero values represented as strings.
4. **Day-scholar authentication is incomplete.** A day scholar is looked up using a roll number only; there is no password or other authentication factor.
5. **GUI administrator menu defect.** `admin_actions()` contains a `while True` loop that repeatedly creates frames rather than waiting for a user event. This can create an unresponsive or continuously growing interface.
6. **CLI sorting defect.** `sort_user_records_by_id()` calls `quick_sort`, but no definition of `quick_sort` appears in the submitted CLI file.
7. **Separate implementations.** GUI and CLI have separate code paths and different connection literals. They are not one unified frontend/backend application.
8. **Laundry reference number.** The displayed random laundry number is generated for the message but is not included in the SQL insert shown in the code.
9. **Input validation and error handling are limited.** Several inputs are parsed directly as integers or dates without comprehensive validation.
10. **Database setup is incomplete in the archive.** There is no complete schema or migration script, so a clean database cannot be initialized from the submitted files alone.

## Suggested next improvements

- Move database and administrator settings to environment variables or a dedicated configuration module.
- Add a verified schema script after confirming the original database structure.
- Hash passwords with a modern password-hashing function and remove plaintext storage.
- Add secure day-scholar authentication and role-based authorization.
- Repair the GUI admin event flow and CLI sorting function.
- Validate numeric/date inputs and handle database exceptions.
- Add tests for registration, login, entry/exit updates, laundry and complaint records.
- Use a persistent laundry request ID rather than generating a display-only random number.

## Accuracy and scope

This documentation describes what is visible in the supplied Python files. It does not claim that the application was deployed, tested against a fresh database, security-reviewed or successfully built in the current environment. No database dump or original schema file was included in the uploaded archive.
