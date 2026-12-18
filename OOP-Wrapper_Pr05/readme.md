# Employee Management System | Python OOP Project 05

## 📌 Project Overview

The Employee Management System is a menu-driven Python application developed using Object-Oriented Programming (OOP) concepts.

This project demonstrates how classes, objects, inheritance, encapsulation, polymorphism, and other OOP features can be used to build a structured and reusable application.

The system allows users to create and manage different types of records, including Persons, Employees, Managers, and Developers.

---

## 🚀 Features

- Create Person Records
- Create Employee Records
- Create Manager Records
- Create Developer Records
- Store records in separate categories
- Display all stored records
- Display individual category details
- Handle multiple objects using lists
- Menu-driven program with continuous execution
- Exit the application safely

---

## 🧠 Object-Oriented Programming Concepts

This project covers the following Python OOP concepts:

### 1. Classes and Objects
- Created multiple classes: `Person`, `Employee`, `Manager`, and `Developer`.
- Created objects to store and manage individual records.

### 2. Constructor (`__init__`)
- Used constructors to initialize object attributes.
- Automatically executes when an object is created.

### 3. Encapsulation
- Used private attributes such as `__emp_id` and `__salary`.
- Demonstrates controlled access to employee information.

### 4. Getter and Setter Methods
- Getter method is used to retrieve private attribute values.
- Setter method is used to update private attribute values.

### 5. Inheritance
- `Manager` and `Developer` classes inherit from the `Employee` class.
- Reuses parent class properties and methods.

### 6. Super() Function
- Used `super()` to call the parent class constructor.
- Reuses the parent class `display()` method.

### 7. Method Overriding
- `Manager` and `Developer` classes override the `display()` method.
- Each child class displays its additional information.

### 8. Polymorphism
- Different objects use the same `display()` method name.
- Each object executes the appropriate class-specific method.

### 9. Lists and Dictionaries
- Used lists to store multiple objects.
- Used a dictionary named `records` to organize records by category.

### 10. Loops and Conditional Statements
- Used `while` loop to continuously display the menu.
- Used `if-elif-else` statements to handle user choices.
- Used `for` loops to display stored records.

---

## 📂 Project Structure

```text
RnW_project/
│
└── OOP-Wrapper_Pr05/
    │
    ├── OOP-Wrapper_Pr05.py
    └── README.md
```

---

## 💻 Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- Visual Studio Code
- Git and GitHub

---

## ⚙️ How to Run the Project

**Step 1:** Make sure Python 3 is installed.

**Step 2:** Clone or download this repository.

**Step 3:** Open the project folder in Visual Studio Code.

**Step 4:** Open the terminal and run:

```bash
python OOP-Wrapper_Pr05.py
```

**Step 5:** Select an option from the menu to create records or display details.

---

## 📋 Available Menu Options

| Option | Description |
|---|---|
| 1 | Create Person |
| 2 | Create Employee |
| 3 | Create Manager |
| 4 | Create Developer |
| 5 | Show Details |
| 6 | Exit |

---

## 📸 Program Output

The application displays a menu where users can select different operations.

Example:

```text
--- Python OOP Project: Employee Management System ---

--Select an option--

1. Create Person
2. Create Employee
3. Create Manager
4. Create Developer
5. Show Details
6. Exit

Enter your choice:
```

---

## 🎯 Learning Objectives

Through this project, I practiced:

- Understanding and implementing OOP principles.
- Creating reusable classes and objects.
- Applying inheritance and encapsulation.
- Working with private attributes.
- Using getter and setter methods.
- Understanding method overriding and polymorphism.
- Managing multiple records using lists and dictionaries.
- Building menu-driven Python applications.

---

## 👨‍💻 Author

**Bhavesh Patil**

GitHub: [@bhaveshmatrix](https://github.com/bhaveshmatrix)

Project: Python OOP Practice – Project 05

**Learning Platform:** Red & White Multimedia Education

---

*This project was developed as part of my Python and Data Science learning journey.*

