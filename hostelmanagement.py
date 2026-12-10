import random
import time
import mysql.connector
from mysql.connector import Error

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="menal123",
  database = "hostel"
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

    # Define other methods as needed...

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

userOperations = []
laundryRequests = []
userRecords = []
dayScholarRecords = []

def save_complaints_to_db(user_id, complaint):
    # Execute INSERT query to store the complaint in the Complaints table
    mycursor.execute("INSERT INTO Complaints (user_id, complaint) VALUES (%s, %s)", (user_id, complaint))
    # Commit the transaction
    mydb.commit()
    print("Thank you for your complaint. It has been registered.")

def register_user_complaint(user_id):
    print("Please enter your complaint: ", end="")
    complaint = input()
    save_complaints_to_db(user_id, complaint)

def sort_user_records_by_id():
    temp = userRecords[:]
    quick_sort(temp, 0, len(temp) - 1)
    userRecords.clear()
    for user in temp:
        userRecords.append(user)

def register_user():
    admin_username = input("Enter admin username: ")
    admin_password = input("Enter admin password: ")

    if admin_username == "ahmad" and admin_password == "1234":
        name = input("Enter user name: ")
        password = str(random.randint(0, 9999))

        # Insert user into the database
        mycursor.execute("INSERT INTO Users (name, password) VALUES (%s, %s)", (name, password))
        mydb.commit()

        # Retrieve the auto-generated user ID
        user_id = mycursor.lastrowid

        print("User registered successfully!")
        print("User ID:", user_id)
        print("Password:", password)

    else:
        print("Invalid admin login details!")

def do_laundry(user_id):
    laundry_type = input("What clothes do you want to give for laundry? (T-shirts/Trousers/Jeans/Shoes): ")
    clothes_count = int(input(f"Enter the total number of {laundry_type}: "))
    date_of_entry = input("Enter the date of entry (DD/MM/YYYY): ")

    days_after = int(input("Enter the number of days after which you want to collect your clothes: "))
    day, month, year = map(int, date_of_entry.split('/'))

    pickup_time = time.mktime((year, month, day + days_after, 0, 0, 0, 0, 0, 0))
    pickup_date = time.strftime("%Y-%m-%d", time.localtime(pickup_time))

    complaint_choice = input("Do you have any laundry-related complaints? (Y/N): ")
    complaints = None
    if complaint_choice.upper() == 'Y':
        complaints = input("Please enter your complaint: ")

    # Generate a random laundry number
    laundry_number = random.randint(0, 999)

    # Insert laundry request into the database
    mycursor.execute("INSERT INTO LaundryRequests (user_id, laundry_type, clothes_count, date_of_entry, pickup_date, complaints) VALUES (%s, %s, %s, %s, %s, %s)",
                   (user_id, laundry_type, clothes_count, date_of_entry, pickup_date, complaints))
    mydb.commit()

    print("Laundry registered successfully!")
    print("Laundry Number:", laundry_number)
    print("Please collect your clothes on:", pickup_date)

def user_login():
    user_id = input("Enter user ID: ")
    password = input("Enter password: ")

    # Execute a SELECT query to check user credentials
    mycursor.execute("SELECT * FROM Users WHERE id = %s AND password = %s", (user_id, password))
    user = mycursor.fetchone()

    if user:
        print("User logged in successfully!")

        print("Choose your action:")
        print("E - Enter the hostel")
        print("L - Leave the hostel")
        print("D - Do laundry")
        print("C - Register a complaint")
        choice = input("Enter your choice: ").upper()

        if choice == 'E':
            enter_count = user[3] + 1
            mycursor.execute("UPDATE Users SET enter_count = %s WHERE id = %s", (enter_count, user_id))
            mydb.commit()
            print("You have entered the hostel.")
            userOperations.append(f"User {user_id} entered the hostel")
            register_user_complaint(user_id)
        elif choice == 'L':
            leave_count = user[4] + 1
            mycursor.execute("UPDATE Users SET leave_count = %s WHERE id = %s", (leave_count, user_id))
            mydb.commit()
            print("You have left the hostel.")
            userOperations.append(f"User {user_id} left the hostel")
            register_user_complaint(user_id)
        elif choice == 'D':
            do_laundry(user_id)
        elif choice == 'C':
            register_user_complaint(user_id)
        else:
            print("Invalid choice! No action taken.")
    else:
        print("User ID or password is incorrect!")

def display_menu():
    print("Hostel Entry and Exit Management System")
    print("1. Register as a user")
    print("2. Log in as a user")
    print("3. Register as a day scholar")
    print("4. Log in as a day scholar")
    print("5. Admin Login")
    print("0. Exit")

def sort_day_scholar_records_by_roll_no():
    dayScholarRecords.sort(key=lambda x: x.rollNo)

def register_day_scholar():
    roll_no = input("Enter day scholar's roll number: ")

    # Check if the day scholar is already registered
    mycursor.execute("SELECT * FROM DayScholars WHERE roll_no = %s", (roll_no,))
    existing_scholar = mycursor.fetchone()
    if existing_scholar:
        print("Day scholar with this roll number already registered!")
        return

    name = input("Enter day scholar's name: ")
    department = input("Enter day scholar's department: ")

    # Insert the new day scholar into the database
    mycursor.execute("INSERT INTO DayScholars (roll_no, name, department, enter_count, leave_count) VALUES (%s, %s, %s, 0, 0)",
                   (roll_no, name, department))
    mydb.commit()

    print("Day scholar registered successfully!")

def day_scholar_login():
    roll_no = input("Enter day scholar's roll number: ")

    # Retrieve the day scholar from the database
    mycursor.execute("SELECT * FROM DayScholars WHERE roll_no = %s", (roll_no,))
    scholar = mycursor.fetchone()

    if scholar:
        print("Day scholar found!")

        print("Choose your action:")
        print("E - Enter the Hostel")
        print("L - Leave the Hostel")
        choice = input("Enter your choice: ").upper()

        if choice == 'E':
            enter_count = scholar[3] + 1
            mycursor.execute("UPDATE DayScholars SET enter_count = %s WHERE roll_no = %s", (enter_count, roll_no))
            mydb.commit()
            print("You have entered the campus.")
        elif choice == 'L':
            leave_count = scholar[4] + 1
            mycursor.execute("UPDATE DayScholars SET leave_count = %s WHERE roll_no = %s", (leave_count, roll_no))
            mydb.commit()
            print("You have left the campus.")
        else:
            print("Invalid choice! No action taken.")
    else:
        print("Day scholar with roll number not found!")

def admin_actions():
    admin_username = input("Enter admin username: ")
    admin_password = input("Enter admin password: ")

    if admin_username == "ahmad" and admin_password == "1234":
        print("Admin logged in successfully!")

        while True:
            print("\nAdmin Actions:")
            print("2. View Laundry Requests")
            print("3. View User Complaints")
            print("4. View Day Scholars' Status")
            print("5. View Hostel Residents' Status")
            print("6. Exit Admin Menu")
            admin_choice = int(input("Enter your choice: "))

            if admin_choice == 2:
                # Execute SELECT query to retrieve laundry requests from the MySQL table
                mycursor.execute("SELECT * FROM LaundryRequests")
                laundry_requests = mycursor.fetchall()
                print("\nLaundry Requests:")
                for request in laundry_requests:
                    print(request)
            elif admin_choice == 3:
                # Execute SELECT query to retrieve user complaints from the MySQL table
                mycursor.execute("SELECT id, complaint FROM Complaints")
                user_complaints = mycursor.fetchall()
                print("\nUser Complaints:")
                for complaint in user_complaints:
                    print("User ID:", complaint[0])
                    print("Complaint:", complaint[1])

            elif admin_choice == 4:
                # Execute SELECT query to retrieve day scholars' status from the MySQL table
                mycursor.execute("SELECT * FROM DayScholars")
                day_scholars_status = mycursor.fetchall()
                print("\nDay Scholars' Status:")
                for scholar in day_scholars_status:
                    print("Roll No:", scholar[0])
                    print("Name:", scholar[1])
                    print("Enter Count:", scholar[3])
                    print("Leave Count:", scholar[4])
            elif admin_choice == 5:
                # Execute SELECT query to retrieve hostel residents' status from the MySQL table
                mycursor.execute("SELECT * FROM Users")
                hostel_residents_status = mycursor.fetchall()
                print("\nHostel Residents' Status:")
                for user in hostel_residents_status:
                    print("User ID:", user[0])
                    print("Name:", user[1])
                    print("Enter Count:", user[3])
                    print("Leave Count:", user[4])
            elif admin_choice == 6:
                print("Exiting Admin Menu")
                break
            else:
                print("Invalid choice! Please try again.")
    else:
        print("Invalid admin login details!")

def main():
    random.seed(time.time())

    while True:
        display_menu()
        choice = int(input("Enter your choice: "))

        if choice == 1:
            register_user()
        elif choice == 2:
            user_login()
        elif choice == 3:
            register_day_scholar()
        elif choice == 4:
            day_scholar_login()
        elif choice == 5:
            admin_actions()
        elif choice == 0:
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
