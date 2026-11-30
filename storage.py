import csv
import os

# Keep the CSV file in the same folder as this Python file.
FILE_NAME = os.path.join(os.path.dirname(__file__), "students.csv")
FIELDS = ["roll_no", "name", "Maths", "Science", "English"]


def load_students():
    if not os.path.exists(FILE_NAME):
        return []

    students = []

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != FIELDS:
                print("CSV file has an incorrect header.")
                return []

            for row in reader:
                try:
                    if not row["roll_no"] or not row["name"]:
                        print("Skipping an incomplete student record.")
                        continue

                    for subject in FIELDS[2:]:
                        mark = int(row[subject])
                        if mark < 0 or mark > 100:
                            raise ValueError

                    int(row["roll_no"])
                    students.append(row)

                except (ValueError, TypeError):
                    print("Skipping an invalid student record.")

        return students

    except (OSError, csv.Error) as error:
        print("Error reading CSV file:", error)
        return []


def save_students(students):
    try:
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(students)

        return True

    except (OSError, csv.Error) as error:
        print("Error saving CSV file:", error)
        return False
