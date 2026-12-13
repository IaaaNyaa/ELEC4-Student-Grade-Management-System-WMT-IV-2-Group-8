# ELEC4-Student-Grade-Management-System-WMT-IV-2-Group-8

### Group Number: 8
### Section: WMT IV - 2

### Members
- Mislang, Angelo U.
- Salosagcol, Ian Deniel C.
- Malibiran, John Reymar B.
- Mendoza, Mart Gil B.
- Farrales, Davidson L.
- Torres, James Angelo N.

---

## Project Overview

- The Student Grade Management System is a web-based application developed using Python, Flask, HTML, CSS, and Jinja2. The system allows users to manage student assessment scores, automatically compute final averages, and determine whether a student has passed or failed based on a predefined passing threshold. This project demonstrates the application of Object-Oriented Programming, Flask routing, HTML forms, input validation, and dynamic template rendering.

---

## Technologies Used

- Python 3
- Flask
- HTML5
- CSS3
- Jinja2
- Git and GitHub

---

## Features

### Student Record Management
- Add student records
- Delete individual student records
- Clear all student records

### Grade Computation
- Calculate average score automatically
- Display Pass or Fail status

### Input Validation
- Reject blank student names
- Reject non-numeric scores
- Reject scores below 0
- Reject scores above 100

### Dynamic Display
- View all student records in a table
- Automatically update displayed information

---

## Object-Oriented Programming

### Student Class

Methods:
- `calculate_average()`
- `get_status()`

### GradeBook Class

Methods:
- `add_student()`
- `delete_student()`
- `clear()`

---

## Folder Structure

```text
project-name/
    L app.py
    L models.py
    L templates/
        L base.html
        L index.html
    L static/
        L style.css
    L README.md
```

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
```

### 2. Navigate to the Project Folder

```bash
cd project-name
```

### 3. Create Virtual Environment

```bash
py -m venv .venv
```

### 4. Activate Virtual Environment

Windows CMD:

```bash
.venv\Scripts\activate
```

Git Bash:

```bash
source .venv/Scripts/activate
```

### 5. Install Flask

```bash
pip install flask
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

---

## How to Use

1. Enter the student's name.
2. Enter Assessment 1 score.
3. Enter Assessment 2 score.
4. Click Add Student Record.
5. View the calculated average and status.
6. Use Delete to remove a record.
7. Use Clear All to remove all records.

---

## Test Cases

| Test Case             | Input         | Expected Result               |
|-----------------------|---------------|-------------------------------|
| Valid Student         | Ana, 80, 90   | Average = 85, Status = Pass   |
| Valid Student         | John, 60, 70  | Average = 65, Status = Fail   |
| Blank Name            | "", 80, 90    | Error Message                 |
| Score Above 100       | 105           | Rejected                      |
| Negative Score        | -5            | Rejected                      |
| Non-numeric Score     | abc           | Rejected                      |

---

## Known Limitations

- Student records are stored in memory only.
- Records are deleted when the application restarts.
- No database integration.
- No user authentication/login system.
- Designed for educational purposes only.

---

## Contributors

| Member                    | Contribution                                          |
|---------------------------|-------------------------------------------------------|
|Mislang, Angelo U.         |Project setup, Flask application structure, and routes |
|Salosagcol, Ian Deniel C.  |CSS styling and responsive design                      |
|Malibiran, John Reymar B.  |Student Grade Management user interface                |
|Mendoza, Mart Gil B.       |Shared HTML template and Jinja2 integration            |
|Farrales, Davidson L.      |Documentation, testing, and README preparation         |
|Torres, James Angelo N.    |Student and GradeBook classes (OOP implementation)     |
