from model import Student
from student import StudentReport
import storage

SUBJECTS = ["Maths", "Science", "English"]


class StudentManager:
    def __init__(self):
        self.students = []
        self.load_students()

    def load_students(self):
        records = storage.load_students()

        for record in records:
            try:
                marks = {}
                for subject in SUBJECTS:
                    marks[subject] = int(record[subject])

                student = Student(int(record["roll_no"]), record["name"], marks)

                if self.find_student(student.roll_no) is None:
                    self.students.append(student)

            except (ValueError, KeyError, TypeError):
                print("A student record could not be loaded.")

    def save_students(self):
        records = []
        for student in self.students:
            record = {"roll_no": student.roll_no, "name": student.name}
            for subject in SUBJECTS:
                record[subject] = student.marks[subject]
            records.append(record)

        return storage.save_students(records)

    def find_student(self, roll_no):
        for student in self.students:
            if student.roll_no == roll_no:
                return student
        return None

    def add_student(self, roll_no, name, marks):
        if self.find_student(roll_no) is not None:
            print("Roll number already exists.")
            return

        student = Student(roll_no, name, marks)
        self.students.append(student)
        if self.save_students():
            print("Student added successfully.")
        else:
            self.students.remove(student)
            print("Student could not be added.")

    def view_student(self, roll_no):
        student = self.find_student(roll_no)
        if student is None:
            print("Student not found.")
        else:
            StudentReport(student).display()

    def view_all_students(self):
        if not self.students:
            print("No student records found.")
            return

        for student in self.students:
            StudentReport(student).display()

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
            print("Marks could not be updated.")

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
            print("Student could not be deleted.")
