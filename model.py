# Student details and database table structure.

# This SQL statement documents the students table design.
# The current application stores records in students.csv.
STUDENT_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    Maths INTEGER NOT NULL,
    Science INTEGER NOT NULL,
    English INTEGER NOT NULL
);
"""


class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
