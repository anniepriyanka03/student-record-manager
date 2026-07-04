import re

FILE_NAME = "students.txt"

# Validate Email
def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# Add Student
def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Student Name: ")
        email = input("Enter Email: ")

        if not validate_email(email):
            raise ValueError("Invalid Email Format!")

        with open(FILE_NAME, "a") as file:
            file.write(f"{roll},{name},{email}\n")

        print("Student Added Successfully!")

    except ValueError as e:
        print("Error:", e)

# Read Students
def read_students():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()

            if len(data) == 0:
                print("No Records Found.")
                return

            print("\n----- Student Records -----")
            for student in data:
                roll, name, email = student.strip().split(",")
                print(f"Roll No : {roll}")
                print(f"Name    : {name}")
                print(f"Email   : {email}")
                print("---------------------------")

    except FileNotFoundError:
        print("No student file found.")

# Main Menu
while True:
    print("\n====== Student Record Manager ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        read_students()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")