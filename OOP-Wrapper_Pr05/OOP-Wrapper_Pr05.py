print("--- Python OOP Project: Employee Management System ---")


            # Employee Class  
class Employee:
    def __init__(self, emp_id, name, age, salary):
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
        print("Name:", self.name) 
        print("Age:", self.age)   
        print("Employee ID:", self.__emp_id)
        print("Salary: $", self.__salary)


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


            # Store Records
records = {
    "Person": [],
    "Employee": [],
    "Manager": []
}

while True:

    print("\n--- Choose an operation ---")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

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

        print("\nChoose details to show:")
        print("1. Person")
        print("2. Employee")
        print("3. Manager")

        detail_choice = input("Enter your choice: ")

        if detail_choice == '1':
            category = "Person"

        elif detail_choice == '2':
            category = "Employee"

        elif detail_choice == '3':
            category = "Manager"

        else:
            print("Invalid choice!")
            continue

        print(f"\n{category} Details:")

                    for item in records[category]:
                        item.display()

        else:
            print("No records found.")

        
    elif choice == '5':

        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")
