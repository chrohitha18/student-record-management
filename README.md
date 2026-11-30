# Student Record Management System

A simple Python application for managing student details and marks. Student records are stored in a CSV file.

## Technologies Used

- **Python** - Main programming language
- **OOP** - Classes and objects
- **CSV** - Student data storage
- **Exception Handling** - Handling invalid input and file errors

## Project Structure

```text
student-record-management/
|
|-- main.py       # Menu and user input
|-- model.py      # Student class and SQL table structure
|-- student.py    # Total, percentage and grade calculation
|-- manager.py    # Add, view, update and delete operations
|-- storage.py    # Read and write CSV records
|-- students.csv  # Student records
|-- README.md     # Project documentation
|-- TEST_CHECKLIST.md
|-- GIT_WORKFLOW.md
|-- .gitignore
```

## How the Program Works

1. The menu accepts an operation from the user.
2. `main.py` collects and checks the required input.
3. `StudentManager` performs the selected operation.
4. `storage.py` reads or saves records in `students.csv`.
5. `StudentReport` calculates total marks, percentage and grade when details are displayed.
6. The menu continues until Exit is selected.

## Features

- Add a student
- View one student's details
- View all students
- Update subject marks
- Delete a student
- Calculate total, percentage and grade
- Check roll numbers and marks before saving

Roll numbers must be positive and unique. Marks must be whole numbers from 0 to 100.

## Grade Calculation

Grades are based on the average of Maths, Science and English marks.

| Average Marks | Grade |
|---|---|
| 90 and above | A+ |
| 80-89 | A |
| 70-79 | B |
| 60-69 | C |
| 40-59 | D |
| Below 40 | Fail |

## How to Run

1. Install Python 3.
2. Open CMD or a terminal in this project folder.
3. Run:

```bash
python main.py
```

Keep `students.csv` in the project folder. No external Python packages are required.

## Data Storage

The application uses `students.csv` for actual record storage. `model.py` also contains the SQL table definition to document the student table structure. The current program does not connect to an SQLite database.
