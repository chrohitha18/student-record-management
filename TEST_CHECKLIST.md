# Test Checklist

Run `python main.py` and test each item.

- [ ] Add a student with valid details.
- [ ] Try adding the same roll number again.
- [ ] View one existing student.
- [ ] Search for a roll number that does not exist.
- [ ] View all student records.
- [ ] Update a student's Maths marks.
- [ ] Try entering marks below 0 or above 100.
- [ ] Try entering letters instead of marks.
- [ ] Delete an existing student.
- [ ] Try deleting a roll number that does not exist.
- [ ] Restart the program and check that saved records remain in `students.csv`.

Expected validation:
- Roll numbers must be positive whole numbers.
- Roll numbers must be unique.
- Marks must be whole numbers from 0 to 100.
- A successful operation should only be reported after the CSV save succeeds.
