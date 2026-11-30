import csv
FILE_NAME = "students.csv"

FIELDS = ["roll_no", "name", "Maths", "Science", "English", "Computer", "Social"]

# Read student records from CSV
def load_students():
    students = []

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDS:
                print("CSV file has an incorrect header.")
                return []

            for row in reader:
                students.append(row)

        return students

    except FileNotFoundError:
        return []

    except OSError:
        print("Error reading student records.")
        return []


# Save student records to CSV
def save_students(students):
    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)

            writer.writeheader()
            writer.writerows(students)

        return True

    except OSError:
        print("Error saving student records.")
        return False
