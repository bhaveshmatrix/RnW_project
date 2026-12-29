from toolkit.datetime_tools import *
from toolkit.math_tools import *
from toolkit.random_tools import *
from toolkit.uuid_tools import *
from toolkit.file_operations import *

def datetime_menu():
    while True:
        print("\nDatetime and Time Operations:")
        print("1. Display Current Date and Time")
        print("2. Calculate Date Difference")
        print("3. Format Date")
        print("4. Stopwatch")
        print("5. Countdown Timer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current Date and Time:", show_current_datetime())

        elif choice == "2":
            first = input("Enter first date (YYYY-MM-DD): ")
            second = input("Enter second date (YYYY-MM-DD): ")
            try:
                print("Difference:", date_difference(first, second), "days")
            except ValueError:
                print("Invalid date format!")

        elif choice == "3":
            date_value = input("Enter date (YYYY-MM-DD): ")
            pattern = input("Enter format (default %d-%m-%Y): ")
            try:
                print("Formatted Date:", format_date(date_value, pattern or "%d-%m-%Y"))
            except ValueError:
                print("Invalid date!")

        elif choice == "4":
            stopwatch()

        elif choice == "5":
            try:
                seconds = int(input("Enter seconds: "))
                countdown_timer(seconds)
            except ValueError:
                print("Enter a valid number!")

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


def math_menu():
    while True:
        print("\nMathematical Operations:")
        print("1. Factorial")
        print("2. Compound Interest")
        print("3. Trigonometry")
        print("4. Area of Circle")
        print("5. Logarithm")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                num = int(input("Enter a number: "))
                print("Factorial:", factorial(num))

            elif choice == "2":
                p = float(input("Enter principal amount: "))
                r = float(input("Enter rate of interest: "))
                t = float(input("Enter time in years: "))
                print("Compound Interest:", compound_interest(p, r, t))

            elif choice == "3":
                angle = float(input("Enter angle in degrees: "))
                print("Trigonometry:", trigonometry(angle))

            elif choice == "4":
                radius = float(input("Enter circle radius: "))
                print("Area of Circle:", circle_area(radius))

            elif choice == "5":
                num = float(input("Enter number: "))
                base = float(input("Enter base (default 10): ") or "10")
                print("Logarithm:", logarithm(num, base))

            elif choice == "6":
                break

            else:
                print("Invalid choice!")

        except (ValueError, ZeroDivisionError) as error:
            print("Error:", error)


def random_menu():
    while True:
        print("\nRandom Data Generation:")
        print("1. Generate Random Number")
        print("2. Generate Random List")
        print("3. Generate Random Password")
        print("4. Generate Random OTP")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                low = int(input("Enter minimum: "))
                high = int(input("Enter maximum: "))
                print("Random Number:", random_number(low, high))

            elif choice == "2":
                count = int(input("Enter list size: "))
                low = int(input("Enter minimum: "))
                high = int(input("Enter maximum: "))
                print("Random List:", random_list(count, low, high))

            elif choice == "3":
                length = int(input("Enter password length: "))
                print("Password:", generate_password(length))

            elif choice == "4":
                digits = int(input("Enter OTP length (default 6): ") or "6")
                print("OTP:", generate_otp(digits))

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except ValueError as error:
            print("Error:", error)


def file_menu():
    while True:
        print("\nFile Operations:")
        print("1. Create File")
        print("2. Write to File")
        print("3. Read File")
        print("4. Append to File")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                name = input("Enter file name: ")
                create_file(name)
                print("File created successfully!")

            elif choice == "2":
                name = input("Enter file name: ")
                data = input("Enter data: ")
                write_file(name, data)
                print("Data written successfully!")

            elif choice == "3":
                name = input("Enter file name: ")
                print("File Content:")
                print(read_file(name))

            elif choice == "4":
                name = input("Enter file name: ")
                data = input("Enter data: ")
                append_file(name, data)
                print("Data appended successfully!")

            elif choice == "5":
                break

            else:
                print("Invalid choice!")

        except OSError as error:
            print("File Error:", error)

def main():
    while True:
        print("\n==============================")
        print("Welcome to Multi-Utility Toolkit")
        print("==============================")
        print("1. Datetime and Time Operations")
        print("2. Mathematical Operations")
        print("3. Random Data Generation")
        print("4. Generate Unique Identifiers (UUID)")
        print("5. File Operations")
        print("6. Explore Module Attributes (dir())")
        print("7. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            datetime_menu()

        elif choice == "2":
            math_menu()

        elif choice == "3":
            random_menu()

        elif choice == "4":
            print("Generated UUID:", generate_uuid())

        elif choice == "5":
            file_menu()

        elif choice == "6":
            import importlib

            name = input("Enter module name: ")

            try:
                module = importlib.import_module(name)
                print(dir(module))
            except ImportError:
                print("Module not found!")

        elif choice == "7":
            print("Thank you for using Multi-Utility Toolkit!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
