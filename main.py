from manager import StudentManager, SUBJECTS


def get_positive_roll_number():
    while True:
        try:
            roll_no = int(input("Enter roll number: "))
            if roll_no > 0:
                return roll_no
            print("Roll number must be positive.")
        except ValueError:
            print("Please enter a whole number.")


def get_marks():
    marks = {}
    for subject in SUBJECTS:
        while True:
            try:
                mark = int(input("Enter " + subject + " marks: "))
                if 0 <= mark <= 100:
                    marks[subject] = mark
                    break
                print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a whole number.")
    return marks


def show_menu():
    print("\n===== Student Record Management System =====")
    print("1. Add Student")
    print("2. View Student Details")
    print("3. View All Students")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Exit")


def main():
    manager = StudentManager()
    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            roll_no = get_positive_roll_number()
            name = input("Enter student name: ").strip()
            if not name:
                print("Name cannot be empty.")
                continue
            manager.add_student(roll_no, name, get_marks())

        elif choice == "2":
            manager.view_student(get_positive_roll_number())

        elif choice == "3":
            manager.view_all_students()

        elif choice == "4":
            roll_no = get_positive_roll_number()
            print("Available subjects:", ", ".join(SUBJECTS))
            subject = input("Enter subject: ").strip().title()
            if subject not in SUBJECTS:
                print("Invalid subject.")
                continue

            while True:
                try:
                    new_mark = int(input("Enter new marks: "))
                    if 0 <= new_mark <= 100:
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Please enter a whole number.")
            manager.update_marks(roll_no, subject, new_mark)

        elif choice == "5":
            manager.delete_student(get_positive_roll_number())

        elif choice == "6":
            print("Thank you for using the system.")
            break

        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
