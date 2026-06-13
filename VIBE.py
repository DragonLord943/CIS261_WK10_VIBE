# Michael Saunders
# CIS261
# WK10 VIBE Coding

"""Student Grade Calculator

This program uses Option A: a list of dictionaries.
Each student record contains:
name, id, test1, test2, test3, average, grade
"""

from pathlib import Path

FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the average of three test scores rounded to 2 decimals."""
    return round((test1 + test2 + test3) / 3, 2)


def calculate_grade(average):
    """Return the letter grade for a numeric average."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(file_name=FILE_NAME):
    """Load student records from a pipe-delimited text file."""
    students = []
    path = Path(file_name)

    try:
        if not path.exists():
            print("No saved student file found. Starting with an empty list.")
            return students

        with path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                record = line.strip()
                if not record or record.startswith("#"):
                    continue

                parts = record.split("|")
                if len(parts) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id, test1, test2, test3, average, grade = parts
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": float(test1),
                        "test2": float(test2),
                        "test3": float(test3),
                        "average": float(average),
                        "grade": grade,
                    }
                )

        print(f"Loaded {len(students)} student record(s) from {file_name}.")
    except FileNotFoundError:
        print("File not found. Starting with an empty list.")
    except OSError as error:
        print(f"Error reading file: {error}")
    except ValueError:
        print("Error reading scores from the file. Some records may be invalid.")

    return students


def save_students(students, file_name=FILE_NAME):
    """Save student records to a pipe-delimited text file."""
    path = Path(file_name)

    try:
        with path.open("w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|{student['test1']:.2f}|"
                    f"{student['test2']:.2f}|{student['test3']:.2f}|"
                    f"{student['average']:.2f}|{student['grade']}\n"
                )
        print(f"Student records saved to {file_name}.")
    except OSError as error:
        print(f"Error saving file: {error}")


def get_valid_float(prompt):
    """Prompt the user until a valid float is entered."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid numeric score.")


def add_student(students):
    """Add a new student record to the list."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    test1 = get_valid_float("Enter Test 1 score: ")
    test2 = get_valid_float("Enter Test 2 score: ")
    test3 = get_valid_float("Enter Test 3 score: ")

    average = calculate_average(test1, test2, test3)
    grade = calculate_grade(average)

    students.append(
        {
            "name": name,
            "id": student_id,
            "test1": test1,
            "test2": test2,
            "test3": test3,
            "average": average,
            "grade": grade,
        }
    )

    save_students(students)
    print(f"Student {name} added successfully.")


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("No student records to display.")
        return

    print("\nStudent Records")
    print("-" * 95)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Avg':>8} {'Grade':>6}")
    print("-" * 95)

    for student in students:
        print(
            f"{student['name']:<15} {student['id']:<10} "
            f"{student['test1']:>8.2f} {student['test2']:>8.2f} "
            f"{student['test3']:>8.2f} {student['average']:>8.2f} "
            f"{student['grade']:>6}"
        )

    print("-" * 95)


def class_statistics(students):
    """Display highest average, lowest average, and class average."""
    if not students:
        print("No student records to analyze.")
        return

    averages = [student["average"] for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_average = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print("-" * 40)
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average:  {lowest:.2f}")
    print(f"Class average:   {class_average:.2f}")
    print("-" * 40)


def search_student(students):
    """Search for a student by name (case-insensitive)."""
    query = input("Enter student name to search: ").strip().lower()

    if not query:
        print("Search term cannot be blank.")
        return

    matches = [student for student in students if query in student["name"].lower()]

    if not matches:
        print("No matching student found.")
        return

    print("\nMatching Students")
    display_students(matches)


def show_menu():
    """Display the menu options to the user."""
    print("\nStudent Grade Calculator")
    print("1. Add student")
    print("2. Display all students")
    print("3. Search student by name")
    print("4. Show class statistics")
    print("5. Save records")
    print("6. Exit (or type ESC)")


def main():
    """Run the student grade calculator program."""
    print("Using Option A: a list of dictionaries.")
    students = load_students()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip().upper()

        if choice in ("ESC", "6"):
            save_students(students)
            print("Thank you for using Student Grade Calculator. Goodbye!")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            class_statistics(students)
        elif choice == "5":
            save_students(students)
        else:
            print("Please enter a valid menu choice.")


if __name__ == "__main__":
    main()

