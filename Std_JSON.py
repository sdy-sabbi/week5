# Student Record Management System (JSON Version)

import json
import time

FILE_NAME = "students.json"
SUBJECTS = ('Math', 'Science', 'English')

# ------------------ File Handling ------------------

def load_data():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

students_list = load_data()

# ------------------ Functions ------------------

def add_student():
    print("\n--- Add New Student ---")
    time.sleep(0.5)

    roll_numbers = {student['roll_number'] for student in students_list}

    while True:
        try:
            roll_number = int(input("Enter roll number: "))
            if roll_number in roll_numbers:
                print("Error: Roll number already exists!")
            else:
                break
        except ValueError:
            print("Error: Enter a valid integer.")

    name = input("Enter name: ")
    marks_dict = {}

    for subject in SUBJECTS:
        while True:
            try:
                marks = int(input(f"Enter {subject} marks: "))
                if 0 <= marks <= 100:
                    marks_dict[subject] = marks
                    break
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Enter valid numeric marks.")

    student_record = {
        "roll_number": roll_number,
        "name": name,
        "marks": marks_dict
    }

    students_list.append(student_record)
    save_data(students_list)

    print("\nStudent added successfully!")
    time.sleep(1)


def view_all_students():
    print("\n--- All Students ---")
    time.sleep(0.5)

    if not students_list:
        print("No records found.")
        return

    print(f"\n{'Roll No':<10} {'Name':<20} {'Math':<8} {'Science':<8} {'English':<8}")
    print("-" * 60)

    for student in students_list:
        print(f"{student['roll_number']:<10} "
              f"{student['name']:<20} "
              f"{student['marks']['Math']:<8} "
              f"{student['marks']['Science']:<8} "
              f"{student['marks']['English']:<8}")


def search_student():
    print("\n--- Search Student ---")

    try:
        roll_number = int(input("Enter roll number: "))
    except ValueError:
        print("Invalid roll number.")
        return

    for student in students_list:
        if student['roll_number'] == roll_number:
            print("\nStudent Found!")
            print(f"Name: {student['name']}")
            print("Marks:")
            for subject in SUBJECTS:
                print(f"{subject}: {student['marks'][subject]}")
            return

    print("Student not found.")


def calculate_average():
    print("\n--- Calculate Average ---")

    try:
        roll_number = int(input("Enter roll number: "))
    except ValueError:
        print("Invalid roll number.")
        return

    for student in students_list:
        if student['roll_number'] == roll_number:
            total = sum(student['marks'].values())
            average = total / len(SUBJECTS)
            print(f"\nStudent: {student['name']}")
            print(f"Average Marks: {average:.2f}")
            return

    print("Student not found.")


def display_menu():
    print("\n" + "=" * 40)
    print("Student Record Management System (JSON)")
    print("=" * 40)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Calculate Average")
    print("5. Exit")
    print("=" * 40)


def main():
    print("Welcome to Student Record Management System!")
    time.sleep(1)

    while True:
        display_menu()

        try:
            choice = int(input("Enter choice (1-5): "))
        except ValueError:
            print("Enter a valid number.")
            continue

        if choice == 1:
            add_student()
        elif choice == 2:
            view_all_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            calculate_average()
        elif choice == 5:
            print("Exiting... Data saved in students.json")
            break
        else:
            print("Invalid choice.")


main()