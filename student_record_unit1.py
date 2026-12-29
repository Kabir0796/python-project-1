"""
Student Record and Academic Management System
Unit 1 - Computational Thinking and Basic Programming

A console-based, menu-driven prototype.
Covers: add student, display records, search, average marks, grades, exit.
"""

# Each student is stored as a dictionary, and all students are kept in one list:
# {
#     "roll": "101",
#     "name": "Asha",
#     "department": "AIML",
#     "semester": 1,
#     "attendance": 88.5,
#     "marks": {"Python": 85.0, "Maths": 72.0}
# }
students = []


def ask_text(prompt):
    """Keep asking until the user types something that is not blank."""
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("  This cannot be empty. Please try again.")


def ask_number(prompt, low, high):
    """Keep asking until the user types a number between low and high."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)
        except ValueError:
            print(f"  Please enter a number between {low} and {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"  The value must be between {low} and {high}.")


def find_student(roll):
    """Return the student with this roll number, or None if not found."""
    for student in students:
        if student["roll"] == roll:
            return student
    return None


def calculate_average(student):
    """Average of all subject marks. Returns 0 if there are no marks."""
    marks = student["marks"]
    if len(marks) == 0:
        return 0.0
    total = 0.0
    for subject in marks:
        total = total + marks[subject]
    return total / len(marks)


def get_grade(average):
    """Convert an average mark into a letter grade."""
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def add_student():
    print("\n--- Add a Student ---")
    roll = ask_text("Roll number: ")
    if find_student(roll) is not None:
        print(f"  Error: roll number {roll} already exists. Nothing was added.")
        return

    name = ask_text("Name: ").title()
    department = ask_text("Department: ").upper()
    semester = int(ask_number("Semester (1-8): ", 1, 8))
    attendance = ask_number("Attendance percentage (0-100): ", 0, 100)

    marks = {}
    count = int(ask_number("How many subjects? (1-10): ", 1, 10))
    for i in range(1, count + 1):
        subject = ask_text(f"Subject {i} name: ").title()
        while subject in marks:
            print("  That subject is already entered. Use a different name.")
            subject = ask_text(f"Subject {i} name: ").title()
        marks[subject] = ask_number(f"Marks in {subject} (0-100): ", 0, 100)

    student = {
        "roll": roll,
        "name": name,
        "department": department,
        "semester": semester,
        "attendance": attendance,
        "marks": marks,
    }
    students.append(student)
    print(f"  Student {name} added successfully.")


def show_student(student):
    """Print one full student record, including the grade."""
    average = calculate_average(student)
    print("-" * 50)
    print(f"Roll Number : {student['roll']}")
    print(f"Name        : {student['name']}")
    print(f"Department  : {student['department']}")
    print(f"Semester    : {student['semester']}")
    print(f"Attendance  : {student['attendance']:.1f}%")
    print("Subject marks:")
    for subject in student["marks"]:
        print(f"  {subject:<20} {student['marks'][subject]:>6.1f}")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {get_grade(average)}")


def display_all_students():
    print("\n--- All Student Records ---")
    if len(students) == 0:
        print("  No student records yet.")
        return
    for student in students:
        show_student(student)


def search_student():
    print("\n--- Search a Student ---")
    roll = ask_text("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print("  No student found with that roll number.")
    else:
        show_student(student)


def show_average():
    print("\n--- Average Marks ---")
    roll = ask_text("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print("  No student found with that roll number.")
    else:
        average = calculate_average(student)
        print(f"  Average marks for {student['name']}: {average:.2f}")


def show_grade():
    print("\n--- Grade ---")
    roll = ask_text("Enter roll number: ")
    student = find_student(roll)
    if student is None:
        print("  No student found with that roll number.")
    else:
        grade = get_grade(calculate_average(student))
        print(f"  Grade for {student['name']}: {grade}")


def show_menu():
    print("\n===== STUDENT RECORD SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Records")
    print("3. Search Student")
    print("4. Calculate Average Marks")
    print("5. Display Grade")
    print("6. Exit")


def main():
    print("Welcome to the Student Record and Academic Management System.")
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            show_average()
        elif choice == "5":
            show_grade()
        elif choice == "6":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
