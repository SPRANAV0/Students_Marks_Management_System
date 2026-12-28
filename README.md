# Student Marks Management System

A simple, menu-driven Python application for storing and managing student marks in memory.

## Features

- Add students with a unique positive numeric ID
- Store student name and marks
- Display all students
- Search for a student by ID
- Calculate the average mark
- List students above a given mark
- Find the student with the highest mark

## Requirements

- Python 3
- No external packages or dependencies

## Getting Started

Clone the repository and run the Python script:

```bash
git clone https://github.com/SPRANAV0/Students_Marks_Management_System.git
cd Students_Marks_Management_System
python student_marks_management_system.py
```

## Using the Application

The program displays a menu and waits for numeric input:

```text
1. Add Student
2. Display All Students
3. Search Student
4. Average Mark of Students
5. Students above the given mark
6. Student with highest mark
7. Exit
```

Choose an option and follow the prompts to enter a student ID, name, or mark.

## Input Rules

- Student IDs must contain digits only and must be positive integers.
- Student IDs must be unique.
- Marks must be between `0` and `600`.
- Students are stored in memory and are cleared when the program exits.

## Available Functions

- `add_student(students, student_id, name, mark)` - Adds a student and validates the ID and mark.
- `display_students(students)` - Prints all stored students.
- `search_student(students, student_id)` - Searches for a student by ID.
- `average_mark(students)` - Calculates the average of all student marks.
- `students_above_mark(students, mark)` - Displays students whose mark is above the supplied mark.
- `highest_mark_student(students)` - Returns the student record with the highest mark.
- `main(students)` - Runs the interactive menu.

## Example

```text
Enter your Choice: 1
Student ID: 101
Name: Alex
Mark: 485
Student added successfully
```

## Project Structure

```text
Students_Marks_Management_System/
├── student_marks_management_system.py
└── README.md
```

## Notes

This project uses a Python dictionary as temporary storage. It does not save data to a file or database.

## License

No license has been specified for this repository.
