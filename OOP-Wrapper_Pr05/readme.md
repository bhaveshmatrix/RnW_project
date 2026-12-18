# Employee Management System – Python OOP Project

## 📌 Project Overview

The Employee Management System is a menu-driven Python project developed using Object-Oriented Programming (OOP) concepts.

This project allows users to create Person, Employee, and Manager records and display their details through a simple interactive menu.

The main objective of this project is to understand and implement Python OOP concepts such as Classes, Objects, Encapsulation, Inheritance, Polymorphism, and Constructors.

## 🚀 Features

- Create Person Records
- Create Employee Records
- Create Manager Records
- Display Person Details
- Display Employee Details
- Display Manager Details
- Store multiple records using Lists and Dictionaries
- Interactive menu-driven interface
- Separate classes for different record types

## 🧠 OOP Concepts Implemented

### 1. Classes and Objects
- Created separate classes for Person, Employee, and Manager.
- Created objects dynamically based on user input.

### 2. Constructor (`__init__`)
- Used constructors to initialize object attributes.
- Assigned values such as name, age, employee ID, salary, and department.

### 3. Encapsulation
- Used private attributes `__emp_id` and `__salary` inside the Employee class.
- Implemented getter and setter methods to access and update private attributes.

### 4. Inheritance
- Manager class inherits from the Employee class.
- Used `super()` to initialize parent class attributes.

### 5. Polymorphism (Method Overriding)
- The Manager class overrides the `display()` method of the Employee class.
- Used `super().display()` to reuse the parent class display functionality.

## 📂 Project Structure

| Class / Component | Description |
|---|---|
| Employee | Stores employee ID, name, age, and salary. |
| Person | Stores name and age. |
| Manager | Inherits Employee and stores department details. |
| Records | Dictionary containing Person, Employee, and Manager lists. |

## ⚙️ Menu Options

The program provides the following operations:

1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming
- Lists and Dictionaries
- Conditional Statements
- Loops
- User Input Handling

## ▶️ How to Run

1. Clone or download the repository.
2. Open the project folder in Visual Studio Code.
3. Open the Employee Management System Python file.
4. Run the Python program.
5. Select an operation from the menu.

## 📚 Learning Outcomes

Through this project, I practiced:

- Implementing OOP concepts in Python.
- Creating and managing multiple classes.
- Understanding inheritance and method overriding.
- Applying encapsulation using private attributes.
- Managing multiple objects using lists and dictionaries.
- Building an interactive menu-driven Python application.

## 👨‍💻 Author

**Bhavesh Patil**

GitHub: [bhaveshmatrix](https://github.com/bhaveshmatrix)

---

*This project was developed as part of my Python programming and OOP learning journey at Red & White Multimedia Education.*