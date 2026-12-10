
# RnW Python Projects

A collection of four Python projects created as part of my Python learning journey at **Red & White (RnW)**. These projects cover fundamental Python concepts such as input/output, data types, loops, conditional statements, lists, and basic data processing.

---

## 1. Interactive Personal Data Collector (PR01)

**File:** `fundamental_pro01.py`

### Description
An interactive command-line program that collects basic personal information from the user and displays it in an organized format. It also shows the data type and memory address of the collected variables and calculates an approximate birth year from the entered age.

### Features
- Takes the user's name as text input.
- Accepts age as an integer.
- Accepts height in meters as a floating-point number.
- Collects the user's favourite number.
- Displays the entered information.
- Shows each variable's data type and memory address using `type()` and `id()`.
- Estimates the birth year using the current year (2026) minus the entered age.

### Python Concepts Used
- `input()` and `print()`
- Variables and data types (`str`, `int`, `float`)
- Type checking with `type()`
- Object identity with `id()`
- Basic arithmetic operations

### How to Run
```bash
python fundamental_pro01.py
```

---

## 2. Pattern Generator and Number Analyzer (PR02)

**File:** `Logic_box-Pr02.py`

### Description
A menu-driven Python program that can generate a simple number pattern and analyze a range of numbers. The user selects an operation from the menu.

### Features
- **Generate a Pattern:** Takes the number of rows and prints a pattern using the `*` character.
- **Analyze a Range of Numbers:** Takes a starting and ending number, identifies each number as even or odd, and calculates the sum of the range.
- **Exit:** Ends the program.
- Displays an error message for an invalid menu choice.

### Python Concepts Used
- `while` loop
- `if`, `elif`, and `else`
- `for` loop and `range()`
- User input and type conversion
- Modulus operator (`%`) for even/odd checking
- Accumulator variable for calculating a sum
- `break`

### How to Run
```bash
python Logic_box-Pr02.py
```

---

## 3. Student Data Organizer (PR03)

**File:** `Collection Manipulator-Pr03.py`

### Description
A menu-driven student record management program. It stores student information and provides menu options to manage and display student records.

### Features
- **Add Student:** Collects Student ID, name, age, grade, date of birth, and subjects.
- Checks whether a Student ID already exists before adding a record.
- Accepts multiple subjects as comma-separated input.
- **Display All Students:** Displays the stored student information.
- **Update Student Information:** Searches using Student ID and allows the user to update student details.
- Includes age input validation while updating a record.
- Provides menu options for deleting a student, displaying subjects offered, and exiting the program.

### Python Concepts Used
- Lists and tuples
- `while` loop
- `if`, `elif`, and `else`
- `for` loop
- `enumerate()`
- `any()` and `len()`
- List methods such as `append()`
- Conditional checks and input validation
- `try` and `except`

### How to Run
```bash
python "Collection Manipulator-Pr03.py"
```

---

## 4. Data Analyzer and Transformer Program (PR04)

**File:** `fundamental_Treat-Pr04.py`

### Description
A menu-driven program designed to accept a one-dimensional array of numbers and provide different data analysis and transformation operations.

### Features
- **Input Data:** Accepts comma-separated numbers and converts them into integers.
- **Display Data Summary:** Displays the total number of elements, minimum value, maximum value, sum, and average.
- **Calculate Factorial:** Provides a menu option to calculate factorial.
- **Filter Data by Threshold:** Provides an option to filter data using a threshold.
- **Sort Data:** Provides an option to sort the data.
- **Display Dataset Statistics:** Provides an option to display dataset statistics.
- **Exit Program:** Exits the application.
- Checks whether data is available before displaying its summary.

### Python Concepts Used
- Lists
- `while` loop
- `if` and `elif` conditions
- User input and type conversion
- `split()` and list comprehension
- `len()`, `min()`, `max()`, and `sum()`
- `round()`
- Basic data processing and calculations

### How to Run
```bash
python fundamental_Treat-Pr04.py
```

---

## Technologies Used

- **Language:** Python
- **Editor:** Visual Studio Code
- **Platform:** Command Line / Terminal
- **Version Control:** Git and GitHub

## Learning Outcomes

Through these four projects, I practised:

- Taking and processing user input.
- Working with Python variables and data types.
- Using conditional statements and loops.
- Creating menu-driven programs.
- Working with lists and tuples.
- Performing basic calculations and data analysis.
- Managing student records.
- Handling input validation and program flow.

---

## Author

**Bhavesh Patil**

GitHub: [@bhaveshmatrix](https://github.com/bhaveshmatrix)

---

*These projects are part of my ongoing Python programming learning journey.*
