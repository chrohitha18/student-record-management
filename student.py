# Student report calculations and display.

class StudentReport:
    def __init__(self, student):
        self.student = student

    def total(self):
        return sum(self.student.marks.values())

    def percentage(self):
        if not self.student.marks:
            return 0
        return self.total() / len(self.student.marks)

    def calculate_grade(self):
        percentage = self.percentage()

        if percentage >= 90:
            return "A+"
        elif percentage >= 80:
            return "A"
        elif percentage >= 70:
            return "B"
        elif percentage >= 60:
            return "C"
        elif percentage >= 40:
            return "D"
        else:
            return "Fail"

    def display(self):
        print("\nRoll Number:", self.student.roll_no)
        print("Name:", self.student.name)

        for subject, mark in self.student.marks.items():
            print(subject + ":", mark)

        print("Total Marks:", self.total())
        print("Percentage: {:.2f}%".format(self.percentage()))
        print("Grade:", self.calculate_grade())
