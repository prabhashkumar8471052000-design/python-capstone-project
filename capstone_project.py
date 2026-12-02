import json
import os

DATA_FILE = "students_data.json"


def load_data():
    """Load student records from a JSON file."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    return {}


def save_data(students):
    """Save student records to a JSON file."""
    with open(DATA_FILE, "w") as file:
        json.dump(students, file, indent=4)


def calculate_grade(percentage):
    """Return letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def add_student(students):
    """Add a new student with marks and attendance."""
    roll_no = input("Enter Roll Number: ").strip()
    if roll_no in students:
        print("Error: Student with this Roll Number already exists!")
        return

    name = input("Enter Student Name: ").strip()
    try:
        python_marks = float(input("Enter Python Marks (out of 100): "))
        math_marks = float(input("Enter Mathematics Marks (out of 100): "))
        linux_marks = float(input("Enter Linux & Git Marks (out of 100): "))
        attendance = float(input("Enter Attendance Percentage (0-100): "))

        if not (0 <= python_marks <= 100 and 0 <= math_marks <= 100 and 0 <= linux_marks <= 100 and 0 <= attendance <= 100):
            print("Error: Marks and attendance must be between 0 and 100.")
            return
    except ValueError:
        print("Error: Invalid input! Please enter numeric values only.")
        return

    total = python_marks + math_marks + linux_marks
    percentage = round(total / 3, 2)
    grade = calculate_grade(percentage)

    students[roll_no] = {
        "name": name,
        "marks": {
            "Python": python_marks,
            "Mathematics": math_marks,
            "Linux_Git": linux_marks
        },
        "total": total,
        "percentage": percentage,
        "grade": grade,
        "attendance": attendance
    }
    save_data(students)
    print(f"Success: Record added for {name} (Grade: {grade}).")


def view_all_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("\nNo student records found.")
        return

    print("\n" + "=" * 75)
    print(f"{'Roll No':<12} {'Name':<20} {'Total':<8} {'Percent':<10} {'Grade':<8} {'Attend %':<10}")
    print("=" * 75)
    for roll_no, info in students.items():
        print(f"{roll_no:<12} {info['name']:<20} {info['total']:<8.1f} {info['percentage']:<10.2f} {info['grade']:<8} {info['attendance']:<10.1f}")
    print("=" * 75)


def search_student(students):
    """Search for a specific student by roll number."""
    roll_no = input("Enter Roll Number to search: ").strip()
    if roll_no not in students:
        print("Student not found!")
        return

    info = students[roll_no]
    print("\n--- Student Report Card ---")
    print(f"Roll Number : {roll_no}")
    print(f"Name        : {info['name']}")
    print(f"Marks       : Python={info['marks']['Python']}, Math={info['marks']['Mathematics']}, Linux={info['marks']['Linux_Git']}")
    print(f"Percentage  : {info['percentage']}% (Grade: {info['grade']})")
    print(f"Attendance  : {info['attendance']}% ({'Eligible' if info['attendance'] >= 75 else 'Low Attendance Warning'})")


def class_analytics(students):
    """Display overall class statistics and top performer."""
    if not students:
        print("\nNo data available for analytics.")
        return

    percentages = [info["percentage"] for info in students.values()]
    avg_score = round(sum(percentages) / len(percentages), 2)
    topper_roll = max(students, key=lambda r: students[r]["percentage"])
    low_attendance = [info["name"] for info in students.values() if info["attendance"] < 75]

    print("\n--- Class Performance Summary ---")
    print(f"Total Students      : {len(students)}")
    print(f"Class Average       : {avg_score}%")
    print(f"Top Performer       : {students[topper_roll]['name']} ({students[topper_roll]['percentage']}%)")
    print(f"Low Attendance (<75%): {', '.join(low_attendance) if low_attendance else 'None'}")


def delete_student(students):
    """Delete a student record."""
    roll_no = input("Enter Roll Number to delete: ").strip()
    if roll_no in students:
        removed = students.pop(roll_no)
        save_data(students)
        print(f"Deleted record of {removed['name']}.")
    else:
        print("Student not found!")


def main():
    students = load_data()
    while True:
        print("\n=== KRMU Student Grade & Attendance Management System ===")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student by Roll No")
        print("4. Class Analytics & Topper")
        print("5. Delete Student Record")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_all_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            class_analytics(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            print("Exiting program. Data saved!")
            break
        else:
            print("Invalid choice! Please select 1 to 6.")


if __name__ == "__main__":
    main()
