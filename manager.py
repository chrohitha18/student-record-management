from model import Student
from student import StudentReport
import storage
SUBJECTS = ["Maths", "Science", "English", "Computer", "Social"]

class StudentManager:

    def __init__(self):
        self.students = []
        self.load_students()

    # Load student records from CSV file
    def load_students(self):
        records = storage.load_students()

        for record in records:
            try:
                roll_no = int(record["roll_no"])
                name = record["name"]

                if roll_no <= 0 or not name:
                    print("Invalid student record.")
                    continue

                marks = {}

                for subject in SUBJECTS:
                    mark = int(record[subject])

                    if mark < 0 or mark > 100:
                        raise ValueError

                    marks[subject] = mark

                if self.find_student(roll_no) is None:
                    student = Student(roll_no, name, marks)
                    self.students.append(student)
                else:
                    print("Duplicate roll number found.")

            except (ValueError, KeyError, TypeError):
                print("Invalid student record. Skipping record.")

    # Save student records to CSV file
    def save_students(self):
        records = []

        for student in self.students:
            record = {
                "roll_no": student.roll_no,
                "name": student.name
            }

            for subject in SUBJECTS:
                record[subject] = student.marks[subject]

            records.append(record)

        return storage.save_students(records)

    # Find student using roll number
    def find_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student

        return None

    # Add a new student
    def add_student(self, roll_no, name, marks):
        if self.find_student(roll_no):
            print("Roll number already exists.")
            return

        student = Student(roll_no, name, marks)
        self.students.append(student)

        if self.save_students():
            print("Student added successfully.")
        else:
            self.students.remove(student)
            print("Error adding student.")

    # View one student
    def view_student(self, roll_no):
        student = self.find_student(roll_no)

        if student:
            StudentReport(student).display()
        else:
            print("Student not found.")

    # View all students
    def view_all_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            StudentReport(student).display()

    # Update student marks
    def update_marks(self, roll_no, subject, new_mark):
        student = self.find_student(roll_no)

        if student is None:
            print("Student not found.")
            return

        if subject not in SUBJECTS:
            print("Invalid subject.")
            return

        old_mark = student.marks[subject]
        student.marks[subject] = new_mark

        if self.save_students():
            print("Marks updated successfully.")
        else:
            student.marks[subject] = old_mark
            print("Error updating marks.")

    # Delete a student
    def delete_student(self, roll_no):
        student = self.find_student(roll_no)

        if student is None:
            print("Student not found.")
            return

        self.students.remove(student)

        if self.save_students():
            print("Student deleted successfully.")
        else:
            self.students.append(student)
            print("Error deleting student.")
