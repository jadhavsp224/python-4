"""Interactive menu for the OOP student academic management system."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent / "src"))
from student_academic import (  # noqa: E402
    AcademicError, AcademicSystem, StorageError,
)
from student_academic import Student, ValidationError


def ask_int(prompt, minimum=0):
    while True:
        try:
            value = int(input(prompt).strip())
            if value < minimum:
                print(f"Enter a whole number of at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Please enter a whole number.")


def add_student_flow(system):
    roll = input("Roll number: ").strip()
    name = input("Student name: ").strip()
    department = input("Department: ").strip()
    system.add_student(Student(roll, name, department))
    print("Student registered and saved.")


def main():
    try:
        system = AcademicSystem()
    except StorageError as exc:
        print(f"Could not load student data: {exc}")
        return

    while True:
        print("\nSTUDENT ACADEMIC MANAGEMENT SYSTEM")
        print("1 Add student  2 Search  3 Update  4 Delete  5 Enter marks")
        print("6 Record attendance  7 Generate report  8 List students  0 Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                add_student_flow(system)
            elif choice == "2":
                student = system.search_student(input("Roll number: ").strip())
                print(student.summary())
                print(f"Department: {student.department}; marks: {len(student.subjects)}; attendance: {student.attendance.percentage:.1f}%")
            elif choice == "3":
                roll = input("Roll number to update: ").strip()
                student = system.search_student(roll)
                name = input(f"Name [{student.name}] (Enter to keep): ").strip() or None
                department = input(f"Department [{student.department}] (Enter to keep): ").strip() or None
                system.update_student(roll, name=name, department=department)
                print("Student updated and saved.")
            elif choice == "4":
                roll = input("Roll number to delete: ").strip()
                student = system.search_student(roll)
                if input(f"Delete {student.name}? (yes/no): ").strip().lower() == "yes":
                    system.delete_student(roll)
                    print("Student deleted and saved.")
                else:
                    print("Delete cancelled.")
            elif choice == "5":
                roll = input("Roll number: ").strip()
                subject = input("Subject: ").strip()
                while True:
                    try:
                        mark = float(input("Mark (0-100): ").strip())
                        system.record_mark(roll, subject, mark)
                        break
                    except ValueError:
                        print("Enter a number between 0 and 100.")
                student = system.search_student(roll)
                print(f"Mark saved. Average: {student.calculate_average():.2f}; grade: {student.calculate_grade()}")
            elif choice == "6":
                roll = input("Roll number: ").strip()
                status = input("Present today? (yes/no): ").strip().lower()
                if status not in {"yes", "no"}:
                    raise ValidationError("Enter yes or no.")
                attendance = system.record_attendance(roll, status == "yes")
                print(f"Attendance saved: {attendance.present}/{attendance.total} ({attendance.percentage:.1f}%).")
            elif choice == "7":
                roll = input("Roll number: ").strip()
                print(system.generate_report(roll))
                print(f"Saved report: {system.save_report(roll)}")
            elif choice == "8":
                students = system.list_students()
                if not students:
                    print("No students registered yet.")
                for student in students:
                    print(student.summary())
            elif choice == "0":
                print("Goodbye. All changes are saved.")
                break
            else:
                print("Invalid choice. Select one of the listed options.")
        except AcademicError as exc:
            print(f"Unable to complete request: {exc}")


if __name__ == "__main__":
    main()

