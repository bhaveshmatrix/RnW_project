print("--- Python OOP Project: Employee Management System ---")


            # Employee Class
class Employee:
    def __init__(self, emp_id , name , age, salary ):
        self.__emp_id = emp_id
        self.name = name
        self.age = age
        self.__salary = salary

    def getter(self):
        return self.__emp_id, self.__salary

    def setter(self, emp_id, salary):
        self.__emp_id = emp_id
        self.__salary = salary

    def display(self):
        print("ID:", self.__emp_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Salary:", self.__salary)


            # Person Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


            # Manager Class
class Manager(Employee):
    def __init__(self, emp_id, name, age, salary, department):
        super().__init__(emp_id, name, age, salary)
        self.department = department

    def display(self):
        print("\nManager Details:")
        super().display()
        print("Department:", self.department)


            # Developer Class
class Developer(Employee):
    def __init__(self, emp_id, name, age, salary, language):
        super().__init__(emp_id, name, age, salary)
        self.language = language

    def display(self):
        print("\nDeveloper Details:")
        super().display()
        print("Language:", self.language)


            # Store Records
records = {
    "Person": [],
    "Employee": [],
    "Manager": [],
    "Developer": []
}

while True:
    print("--Select an option--")
    print("\n1. Create Person")
    print("2. Create Employee")
    print("3. Create Manager")
    print("4. Create Developer")
    print("5. Show Details")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        person = Person(name, age)
        records["Person"].append(person)
        print("Person created successfully!!")

    elif choice == '2':
        emp_id = input("Enter Employee ID: ")
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        salary = float(input("Enter salary: "))
        employee = Employee(emp_id, name, age, salary)
        records["Employee"].append(employee)
        print("Employee created successfully!!")

    elif choice == '3':
        emp_id = input("Enter Employee ID: ")
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        salary = float(input("Enter salary: "))
        department = input("Enter department: ")
        manager = Manager(emp_id, name, age, salary, department)
        records["Manager"].append(manager)
        print("Manager created successfully!!")

    elif choice == '4':
        emp_id = input("Enter Employee ID: ")
        name = input("Enter name: ")
        age = int(input("Enter age: "))
        salary = float(input("Enter salary: "))
        language = input("Enter programming language: ")
        developer = Developer(emp_id, name, age, salary, language)
        records["Developer"].append(developer)
        print("Developer created successfully!!")


    
    elif choice == '5':
        print("\n--- Details ---")
        for category, items in records.items():
            print(f"\n{category} Records:")
            if not items:
                print("No records found.")
            for item in items:
                item.display()

    elif choice == '6':
        print("Exiting the program.")
        break
    else:
        print("Invalid choice. Please try again.")

    

