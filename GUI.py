import random
import time
import mysql.connector
from mysql.connector import Error
import tkinter as tk
from tkinter import messagebox
from tkinter.ttk import Scrollbar, Frame
from tkinter import Canvas
from tkinter import Tk, Frame, Label, Entry, Button, OptionMenu, messagebox
from tkinter import ttk

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="khalil2917",
    database="hostel"
)

mycursor = mydb.cursor()

class User:
    def __init__(self, user_id, name, password):
        self.id = user_id
        self.name = name
        self.password = password
        self.enterCount = 0
        self.leaveCount = 0
        self.complaints = []

    def save_to_database(self):
        sql = "INSERT INTO Users (name, password) VALUES (%s, %s)"
        val = (self.name, self.password)
        mycursor.execute(sql, val)
        mydb.commit()
        self.id = mycursor.lastrowid
class Laundry:
    def __init__(self, user_id, laundry_number):
        self.userId = user_id
        self.laundryNumber = laundry_number

class DayScholar:
    def __init__(self, roll_no, name, department):
        self.rollNo = roll_no
        self.name = name
        self.department = department
        self.enterCount = 0
        self.leaveCount = 0

class HostelManagementGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hostel Entry and Exit Management System")
        self.root.geometry("400x400")

        # Create a style object
        self.style = ttk.Style()

        # Configure the style for various elements
        self.style.configure("TFrame", background="#e1d8b2")
        self.style.configure("TButton", background="#5eaaa8", foreground="black", font=("Helvetica", 12, "bold"))
        self.style.map("TButton", background=[("active", "#76c7c0")])
        self.style.configure("TLabel", background="#e1d8b2", foreground="#4a4a4a", font=("Helvetica", 12))
        self.style.configure("TEntry", background="black", font=("Helvetica", 12))

        self.main_frame = ttk.Frame(self.root)
        self.main_frame.pack(fill='both', expand=True)

        buttons_frame = ttk.Frame(self.main_frame)
        buttons_frame.pack(pady=20)

        ttk.Button(buttons_frame, text="Register as a user", command=self.register_user).pack(fill='x', padx=30, pady=5)
        ttk.Button(buttons_frame, text="Log in as a user", command=self.login_user).pack(fill='x', padx=10, pady=5)
        ttk.Button(buttons_frame, text="Register as a day scholar", command=self.register_day_scholar).pack(fill='x', padx=10, pady=5)
        ttk.Button(buttons_frame, text="Log in as a day scholar", command=self.login_day_scholar).pack(fill='x', padx=10, pady=5)
        ttk.Button(buttons_frame, text="Admin Login", command=self.admin_login).pack(fill='x', padx=10, pady=5)
        ttk.Button(buttons_frame, text="Exit", command=root.quit).pack(fill='x', padx=10, pady=5)

    def register_user(self):
        def register():
            admin_username = admin_username_entry.get()
            admin_password = admin_password_entry.get()

            if admin_username == "ahmad" and admin_password == "1234":
                name = name_entry.get()
                password = str(random.randint(0, 9999))

                # Insert user into the database
                mycursor.execute("INSERT INTO Users (name, password) VALUES (%s, %s)", (name, password))
                mydb.commit()

                # Retrieve the auto-generated user ID
                user_id = mycursor.lastrowid

                messagebox.showinfo("Registration Successful", f"User registered successfully!\nUser ID: {user_id}\nPassword: {password}")
            else:
                messagebox.showerror("Error", "Invalid admin login details!")

        register_frame = tk.Frame(self.root)
        register_frame.pack(pady=20)

        admin_username_label = tk.Label(register_frame, text="Enter admin username:")
        admin_username_label.pack()
        admin_username_entry = tk.Entry(register_frame)
        admin_username_entry.pack()

        admin_password_label = tk.Label(register_frame, text="Enter admin password:")
        admin_password_label.pack()
        admin_password_entry = tk.Entry(register_frame, show="*")
        admin_password_entry.pack()

        name_label = tk.Label(register_frame, text="Enter user name:")
        name_label.pack()
        name_entry = tk.Entry(register_frame)
        name_entry.pack()

        register_button = tk.Button(register_frame, text="Register", command=register)
        register_button.pack()

    def login_user(self):
        def login():
            user_id = user_id_entry.get()
            password = password_entry.get()

            # Execute a SELECT query to check user credentials
            mycursor.execute("SELECT * FROM Users WHERE id = %s AND password = %s", (user_id, password))
            user = mycursor.fetchone()

            if user:
                messagebox.showinfo("Login Successful", "User logged in successfully!")
                self.user_actions(user_id)
            else:
                messagebox.showerror("Error", "User ID or password is incorrect!")

        login_frame = tk.Frame(self.root)
        login_frame.pack(pady=20)

        user_id_label = tk.Label(login_frame, text="Enter user ID:")
        user_id_label.pack()
        user_id_entry = tk.Entry(login_frame)
        user_id_entry.pack()

        password_label = tk.Label(login_frame, text="Enter password:")
        password_label.pack()
        password_entry = tk.Entry(login_frame, show="*")
        password_entry.pack()

        login_button = tk.Button(login_frame, text="Login", command=login)
        login_button.pack()

    def user_actions(self, user_id):
        def enter_hostel():
            mycursor.execute("UPDATE Users SET enter_count = enter_count + 1 WHERE id = %s", (user_id,))
            mydb.commit()
            messagebox.showinfo("Entry", "You have entered the hostel.")
            self.register_complaint(user_id)

        def leave_hostel():
            mycursor.execute("UPDATE Users SET leave_count = leave_count + 1 WHERE id = %s", (user_id,))
            mydb.commit()
            messagebox.showinfo("Exit", "You have left the hostel.")
            self.register_complaint(user_id)

        def do_laundry():
            def register_laundry():
                laundry_type = laundry_type_entry.get()
                clothes_count = int(clothes_count_entry.get())
                date_of_entry = date_of_entry_entry.get()
                days_after = int(days_after_entry.get())

                day, month, year = map(int, date_of_entry.split('/'))
                pickup_time = time.mktime((year, month, day + days_after, 0, 0, 0, 0, 0, 0))
                pickup_date = time.strftime("%Y-%m-%d", time.localtime(pickup_time))

                complaint_choice = complaint_choice_var.get()
                complaints = None
                if complaint_choice == 'Y':
                    complaints = complaint_entry.get()

                # Generate a random laundry number
                laundry_number = random.randint(0, 999)

                # Insert laundry request into the database
                mycursor.execute("INSERT INTO LaundryRequests (user_id, laundry_type, clothes_count, date_of_entry, pickup_date, complaints) VALUES (%s, %s, %s, %s, %s, %s)",
                               (user_id, laundry_type, clothes_count, date_of_entry, pickup_date, complaints))
                mydb.commit()

                messagebox.showinfo("Laundry Registration", "Laundry registered successfully!\nLaundry Number: {}\nPlease collect your clothes on: {}".format(laundry_number, pickup_date))

            laundry_frame = tk.Frame(self.root)
            laundry_frame.pack(pady=20)

            laundry_type_label = tk.Label(laundry_frame, text="What clothes do you want to give for laundry?")
            laundry_type_label.pack()
            laundry_type_var = tk.StringVar()
            laundry_type_var.set("T-shirts")
            laundry_type_options = ["T-shirts", "Trousers", "Jeans", "Shoes"]
            laundry_type_dropdown = tk.OptionMenu(laundry_frame, laundry_type_var, *laundry_type_options)
            laundry_type_dropdown.pack()

            clothes_count_label = tk.Label(laundry_frame, text="Enter the total number of clothes:")
            clothes_count_label.pack()
            clothes_count_entry = tk.Entry(laundry_frame)
            clothes_count_entry.pack()

            date_of_entry_label = tk.Label(laundry_frame, text="Enter the date of entry (DD/MM/YYYY):")
            date_of_entry_label.pack()
            date_of_entry_entry = tk.Entry(laundry_frame)
            date_of_entry_entry.pack()

            days_after_label = tk.Label(laundry_frame, text="Enter the number of days for pickup:")
            days_after_label.pack()
            days_after_entry = tk.Entry(laundry_frame)
            days_after_entry.pack()

            complaint_choice_label = tk.Label(laundry_frame, text="Do you have any laundry-related complaints?")
            complaint_choice_label.pack()
            complaint_choice_var = tk.StringVar()
            complaint_choice_var.set("N")
            complaint_choice_options = ["Y", "N"]
            complaint_choice_dropdown = tk.OptionMenu(laundry_frame, complaint_choice_var, *complaint_choice_options)
            complaint_choice_dropdown.pack()

            complaint_entry = tk.Entry(laundry_frame)
            complaint_entry.pack()

            register_button = tk.Button(laundry_frame, text="Register Laundry", command=register_laundry)
            register_button.pack()

        def register_complaint():
            def submit_complaint():
                complaint = complaint_entry.get()
                save_complaints_to_db(user_id, complaint)
                messagebox.showinfo("Complaint Registered", "Thank you for your complaint. It has been registered.")

            complaint_frame = tk.Frame(self.root)
            complaint_frame.pack(pady=20)

            complaint_label = tk.Label(complaint_frame, text="Please enter your complaint:")
            complaint_label.pack()
            complaint_entry = tk.Entry(complaint_frame)
            complaint_entry.pack()

            submit_button = tk.Button(complaint_frame, text="Submit Complaint", command=submit_complaint)
            submit_button.pack()

        user_actions_frame = tk.Frame(self.root)
        user_actions_frame.pack(pady=20)

        enter_button = tk.Button(user_actions_frame, text="Enter the hostel", command=enter_hostel)
        enter_button.pack()

        leave_button = tk.Button(user_actions_frame, text="Leave the hostel", command=leave_hostel)
        leave_button.pack()

        laundry_button = tk.Button(user_actions_frame, text="Do laundry", command=do_laundry)
        laundry_button.pack()

        complaint_button = tk.Button(user_actions_frame, text="Register a complaint", command=register_complaint)
        complaint_button.pack()

    def register_day_scholar(self):
        def create_dayscholars_table():
            try:
                mycursor.execute("""
                    CREATE TABLE IF NOT EXISTS dayscholars (
                        roll_no INT PRIMARY KEY,
                        name VARCHAR(255),
                        department VARCHAR(255),
                        enter_count INT DEFAULT 0,
                        leave_count INT DEFAULT 0
                    )
                """)
                mydb.commit()
                print("Table 'dayscholars' created successfully!")
            except Error as e:
                print(f"Error creating 'dayscholars' table: {e}")

        # Call the function to create the table
        create_dayscholars_table()
        def register():
            roll_no = roll_no_entry.get()

            # Check if the day scholar is already registered
            mycursor.execute("SELECT * FROM DayScholars WHERE roll_no = %s", (roll_no,))
            existing_scholar = mycursor.fetchone()
            if existing_scholar:
                messagebox.showerror("Error", "Day scholar with this roll number already registered!")
                return

            name = name_entry.get()
            department = department_entry.get()

            # Insert the new day scholar into the database
            mycursor.execute("INSERT INTO DayScholars (roll_no, name, department, enter_count, leave_count) VALUES (%s, %s, %s, 0, 0)",
                           (roll_no, name, department))
            mydb.commit()

            messagebox.showinfo("Registration Successful", "Day scholar registered successfully!")

        register_frame = tk.Frame(self.root)
        register_frame.pack(pady=20)

        roll_no_label = tk.Label(register_frame, text="Enter day scholar's roll number:")
        roll_no_label.pack()
        roll_no_entry = tk.Entry(register_frame)
        roll_no_entry.pack()

        name_label = tk.Label(register_frame, text="Enter day scholar's name:")
        name_label.pack()
        name_entry = tk.Entry(register_frame)
        name_entry.pack()

        department_label = tk.Label(register_frame, text="Enter day scholar's department:")
        department_label.pack()
        department_entry = tk.Entry(register_frame)
        department_entry.pack()

        register_button = tk.Button(register_frame, text="Register", command=register)
        register_button.pack()

    def login_day_scholar(self):
        def login():
            roll_no = roll_no_entry.get()

            # Retrieve the day scholar from the database
            mycursor.execute("SELECT * FROM DayScholars WHERE roll_no = %s", (roll_no,))
            scholar = mycursor.fetchone()

            if scholar:
                messagebox.showinfo("Login Successful", "Day scholar found!")
                self.day_scholar_actions(roll_no)
            else:
                messagebox.showerror("Error", "Day scholar with roll number not found!")

        login_frame = tk.Frame(self.root)
        login_frame.pack(pady=20)

        roll_no_label = tk.Label(login_frame, text="Enter day scholar's roll number:")
        roll_no_label.pack()
        roll_no_entry = tk.Entry(login_frame)
        roll_no_entry.pack()

        login_button = tk.Button(login_frame, text="Login", command=login)
        login_button.pack()

    def day_scholar_actions(self, roll_no):
        def enter_campus():
            mycursor.execute("UPDATE DayScholars SET enter_count = enter_count + 1 WHERE roll_no = %s", (roll_no,))
            mydb.commit()
            messagebox.showinfo("Entry", "You have entered the campus.")

        def leave_campus():
            mycursor.execute("UPDATE DayScholars SET leave_count = leave_count + 1 WHERE roll_no = %s", (roll_no,))
            mydb.commit()
            messagebox.showinfo("Exit", "You have left the campus.")

        day_scholar_actions_frame = tk.Frame(self.root)
        day_scholar_actions_frame.pack(pady=20)

        enter_button = tk.Button(day_scholar_actions_frame, text="Enter the campus", command=enter_campus)
        enter_button.pack()

        leave_button = tk.Button(day_scholar_actions_frame, text="Leave the campus", command=leave_campus)
        leave_button.pack()

    def admin_login(self):
        def admin_actions():
            while True:
                admin_actions_frame = tk.Frame(self.root)
                admin_actions_frame.pack(pady=20)

                view_laundry_button = tk.Button(admin_actions_frame, text="2. View Laundry Requests", command=self.view_laundry_requests)
                view_laundry_button.pack()

                view_complaints_button = tk.Button(admin_actions_frame, text="3. View User Complaints", command=self.view_user_complaints)
                view_complaints_button.pack()

                view_day_scholars_button = tk.Button(admin_actions_frame, text="4. View Day Scholars' Status", command=self.view_day_scholars_status)
                view_day_scholars_button.pack()

                view_hostel_residents_button = tk.Button(admin_actions_frame, text="5. View Hostel Residents' Status", command=self.view_hostel_residents_status)
                view_hostel_residents_button.pack()

                exit_button = tk.Button(admin_actions_frame, text="6. Exit Admin Menu", command=admin_actions_frame.destroy)
                exit_button.pack()

        def login():
            admin_username = admin_username_entry.get()
            admin_password = admin_password_entry.get()

            if admin_username == "ahmad" and admin_password == "1234":
                messagebox.showinfo("Login Successful", "Admin logged in successfully!")
                admin_actions()
            else:
                messagebox.showerror("Error", "Invalid admin login details!")

        admin_login_frame = tk.Frame(self.root)
        admin_login_frame.pack(pady=20)

        admin_username_label = tk.Label(admin_login_frame, text="Enter admin username:")
        admin_username_label.pack()
        admin_username_entry = tk.Entry(admin_login_frame)
        admin_username_entry.pack()

        admin_password_label = tk.Label(admin_login_frame, text="Enter admin password:")
        admin_password_label.pack()
        admin_password_entry = tk.Entry(admin_login_frame, show="*")
        admin_password_entry.pack()

        login_button = tk.Button(admin_login_frame, text="Login", command=login)
        login_button.pack()

    def view_laundry_requests(self):
        # Execute SELECT query to retrieve laundry requests from the MySQL table
        mycursor.execute("SELECT * FROM LaundryRequests")
        laundry_requests = mycursor.fetchall()

        if laundry_requests:
            messagebox.showinfo("Laundry Requests", "\n".join(map(str, laundry_requests)))
        else:
            messagebox.showinfo("No Laundry Requests", "No laundry requests found.")

    def view_user_complaints(self):
        # Execute SELECT query to retrieve user complaints from the MySQL table
        mycursor.execute("SELECT id, complaint FROM Complaints")
        user_complaints = mycursor.fetchall()

        if user_complaints:
            messagebox.showinfo("User Complaints", "\n".join([f"User ID: {complaint[0]}\nComplaint: {complaint[1]}" for complaint in user_complaints]))
        else:
            messagebox.showinfo("No User Complaints", "No user complaints found.")

    def view_day_scholars_status(self):
        # Execute SELECT query to retrieve day scholars' status from the MySQL table
        mycursor.execute("SELECT * FROM DayScholars")
        day_scholars_status = mycursor.fetchall()

        if day_scholars_status:
            messagebox.showinfo("Day Scholars' Status", "\n".join(map(str, day_scholars_status)))
        else:
            messagebox.showinfo("No Day Scholars", "No day scholars found.")

    def view_hostel_residents_status(self):
        # Execute SELECT query to retrieve hostel residents' status from the MySQL table
        mycursor.execute("SELECT * FROM Users")
        hostel_residents_status = mycursor.fetchall()

        if hostel_residents_status:
            messagebox.showinfo("Hostel Residents' Status", "\n".join(map(str, hostel_residents_status)))
        else:
            messagebox.showinfo("No Hostel Residents", "No hostel residents found.")

def save_complaints_to_db(user_id, complaint):
    # Execute INSERT query to store the complaint in the Complaints table
    mycursor.execute("INSERT INTO Complaints (user_id, complaint) VALUES (%s, %s)", (user_id, complaint))
    # Commit the transaction
    mydb.commit()

# ... (Rest of the code remains unchanged) ...

if __name__ == "__main__":
    root = tk.Tk()
    app = HostelManagementGUI(root)
    root.mainloop()
                