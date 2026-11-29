# =====================================================
# STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM
# Unit 2 - Python Data Structures and Collections
# =====================================================

# List: Stores all student dictionaries
students = []


# ---------------- MENU ----------------

def display_menu():
    print("\n" + "=" * 48)
    print("     STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 48)
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Marks")
    print("7. Find Highest Scorer")
    print("8. List Students by Department")
    print("9. Count Total Students")
    print("10. Display Unique Departments and Subjects")
    print("0. Exit")
    print("=" * 48)


# ---------------- ADD STUDENT ----------------

def add_student():
    print("\n--- ADD NEW STUDENT ---")

    roll = input("Enter Roll Number: ").strip()

    if not roll:
        print("Roll Number cannot be empty!")
        return

    for student in students:
        if student["roll_number"][0] == roll:
            print("Duplicate Roll Number! Student already exists.")
            return

    name = input("Enter Student Name: ").strip().title()
    department = input("Enter Department: ").strip().upper()
    reg_no = input("Enter Registration Number: ").strip()
    dob_input = input("Enter Date of Birth (DD-MM-YYYY): ").strip()
    email = input("Enter Email: ").strip()

    if not all([name, department, reg_no, dob_input, email]):
        print("All details are required!")
        return

    try:
        dob_parts = dob_input.split("-")
        if len(dob_parts) != 3:
            raise ValueError

        day, month, year = map(int, dob_parts)

        if not (1 <= day <= 31 and 1 <= month <= 12 and year > 0):
            raise ValueError

        # Tuple: Fixed student identity details
        roll_tuple = (roll,)
        registration_tuple = (reg_no,)
        dob_tuple = (day, month, year)

        subjects_input = input(
            "Enter Subjects separated by commas: "
        )
        subjects = [
            s.strip().title()
            for s in subjects_input.split(",")
            if s.strip()
        ]

        if not subjects:
            print("At least one subject is required!")
            return

        marks_input = input(
            "Enter Marks in same order separated by commas: "
        )
        marks = [float(m.strip()) for m in marks_input.split(",")]

        if len(marks) != len(subjects):
            print("Number of marks must match number of subjects!")
            return

        if any(m < 0 or m > 100 for m in marks):
            print("Marks must be between 0 and 100!")
            return

        attendance = float(input("Enter Attendance Percentage: "))

        if not 0 <= attendance <= 100:
            print("Attendance must be between 0 and 100!")
            return

        clubs_input = input(
            "Enter Student Clubs separated by commas (or NA): "
        )
        clubs = {
            c.strip().title()
            for c in clubs_input.split(",")
            if c.strip() and c.strip().upper() != "NA"
        }

        # Dictionary: Complete student profile
        student = {
            "roll_number": roll_tuple,
            "registration_number": registration_tuple,
            "name": name,
            "department": department,
            "dob": dob_tuple,
            "subjects": subjects,
            "marks": marks,
            "attendance": [attendance],
            "email": email,
            "clubs": clubs
        }

        students.append(student)
        print("\nStudent added successfully!")

    except ValueError:
        print("Invalid input! Please enter correct values.")


# ---------------- DISPLAY STUDENTS ----------------

def display_students():
    print("\n--- ALL STUDENT RECORDS ---")

    if not students:
        print("No student records found!")
        return

    for student in students:
        print("\n" + "-" * 40)
        print("Roll Number:", student["roll_number"][0])
        print("Registration Number:", student["registration_number"][0])
        print("Name:", student["name"])
        print("Department:", student["department"])
        print("Date of Birth:", student["dob"])
        print("Subjects:", student["subjects"])
        print("Marks:", student["marks"])
        print("Attendance:", student["attendance"][0], "%")
        print("Email:", student["email"])
        print("Clubs:", student["clubs"])


# ---------------- SEARCH STUDENT ----------------

def search_student():
    print("\n--- SEARCH STUDENT ---")

    roll = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_number"][0] == roll:
            print("\nStudent Found!")
            print("Name:", student["name"])
            print("Department:", student["department"])
            print("Subjects:", student["subjects"])
            print("Marks:", student["marks"])
            print("Email:", student["email"])
            print("Attendance:", student["attendance"][0], "%")
            return

    print("Student Not Found!")


# ---------------- UPDATE STUDENT ----------------

def update_student():
    print("\n--- UPDATE STUDENT ---")

    roll = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_number"][0] == roll:

            print("\n1. Update Name")
            print("2. Update Department")
            print("3. Update Email")
            print("4. Update Marks")
            print("5. Update Attendance")
            print("6. Update Subjects")

            choice = input("Select option: ")

            try:
                if choice == "1":
                    value = input("Enter New Name: ").strip()
                    if not value:
                        print("Name cannot be empty!")
                        return
                    student["name"] = value.title()

                elif choice == "2":
                    value = input("Enter New Department: ").strip()
                    if not value:
                        print("Department cannot be empty!")
                        return
                    student["department"] = value.upper()

                elif choice == "3":
                    value = input("Enter New Email: ").strip()
                    if not value:
                        print("Email cannot be empty!")
                        return
                    student["email"] = value

                elif choice == "4":
                    value = input("Enter New Marks separated by commas: ")
                    marks = [float(m.strip()) for m in value.split(",")]

                    if len(marks) != len(student["subjects"]):
                        print("Marks count must match subject count!")
                        return

                    if not marks or any(m < 0 or m > 100 for m in marks):
                        print("Invalid marks!")
                        return

                    student["marks"] = marks

                elif choice == "5":
                    attendance = float(input("Enter New Attendance: "))

                    if not 0 <= attendance <= 100:
                        print("Attendance must be between 0 and 100!")
                        return

                    student["attendance"] = [attendance]

                elif choice == "6":
                    value = input("Enter New Subjects separated by commas: ")
                    subjects = [
                        s.strip().title()
                        for s in value.split(",") if s.strip()
                    ]

                    if len(subjects) != len(student["marks"]):
                        print("Subject count must match marks count!")
                        return

                    student["subjects"] = subjects

                else:
                    print("Invalid option!")
                    return

                print("Student Record Updated Successfully!")
                return

            except ValueError:
                print("Invalid input!")

    print("Student Not Found!")


# ---------------- DELETE STUDENT ----------------

def delete_student():
    print("\n--- DELETE STUDENT ---")

    roll = input("Enter Roll Number: ").strip()

    for student in students:
        if student["roll_number"][0] == roll:
            print("Student:", student["name"])

            confirm = input("Confirm deletion? (yes/no): ").lower()

            if confirm == "yes":
                students.remove(student)
                print("Student Deleted Successfully!")
            else:
                print("Deletion Cancelled!")

            return

    print("Student Not Found!")


# ---------------- AVERAGE MARKS ----------------

def calculate_average():
    print("\n--- STUDENT AVERAGE MARKS ---")

    if not students:
        print("No student records found!")
        return

    for student in students:
        average = sum(student["marks"]) / len(student["marks"])
        print(student["name"], "Average:", round(average, 2))


# ---------------- HIGHEST SCORER ----------------

def highest_scorer():
    print("\n--- HIGHEST SCORER ---")

    if not students:
        print("No student records found!")
        return

    top_student = max(
        students,
        key=lambda s: sum(s["marks"]) / len(s["marks"])
    )

    average = sum(top_student["marks"]) / len(top_student["marks"])

    print("Highest Scorer:", top_student["name"])
    print("Roll Number:", top_student["roll_number"][0])
    print("Department:", top_student["department"])
    print("Average Marks:", round(average, 2))


# ---------------- DEPARTMENT LIST ----------------

def list_by_department():
    print("\n--- STUDENTS BY DEPARTMENT ---")

    department = input("Enter Department: ").strip().upper()

    found = False

    for student in students:
        if student["department"] == department:
            print(
                student["roll_number"][0],
                "-",
                student["name"]
            )
            found = True

    if not found:
        print("No students found in this department!")


# ---------------- COUNT STUDENTS ----------------

def count_students():
    print("\nTotal Students:", len(students))


# ---------------- SET OPERATIONS ----------------

def display_unique_data():
    print("\n--- UNIQUE DEPARTMENTS AND SUBJECTS ---")

    departments = {s["department"] for s in students}

    subjects = {
        subject
        for student in students
        for subject in student["subjects"]
    }

    clubs = {
        club
        for student in students
        for club in student["clubs"]
    }

    print("Unique Departments:", departments)
    print("Unique Subjects:", subjects)
    print("Unique Clubs:", clubs)


# ---------------- MAIN PROGRAM ----------------

def main():
    while True:
        display_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_student()

        elif choice == "2":
            display_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            calculate_average()

        elif choice == "7":
            highest_scorer()

        elif choice == "8":
            list_by_department()

        elif choice == "9":
            count_students()

        elif choice == "10":
            display_unique_data()

        elif choice == "0":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# Program execution
if __name__ == "__main__":
    main()