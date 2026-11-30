
import csv
import os

FILE_NAME = "students.csv"

FIELDS = ["roll_no", "name", "Maths", "Science", "English", "Computer", "Social"]

def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                students.append(row)

        return students

    except FileNotFoundError:
        return []

def save_students(students):
    try:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)

            writer.writeheader()
            writer.writerows(students)

        return True

    except OSError:
        print("Error saving student records.")
        return False
