import datetime
import time
import math
import random
import string
import uuid
import file_operations


while True:

    print("==============================")
    print("Welcome to Multi-Utility Toolkit")
    print("==============================")

    print("Choose an option:")
    print("1. Datetime and Time Operations")
    print("2. Mathematical Operations")
    print("3. Random Data Generation")
    print("4. Generate Unique Identifiers (UUID)")
    print("5. File Operations (Custom Module)")
    print("6. Explore Module Attributes (dir())")
    print("7. Exit")

    print("==============================")

    choice = input("Enter your choice (1-7): ")

    # DATETIME OPERATIONS

    if choice == '1':

        while True:

            print("\nDatetime and Time Operations:")
            print("1. Display Current Date and Time")
            print("2. Calculate Difference Between Two Dates")
            print("3. Format Date into Custom Format")
            print("4. Stopwatch")
            print("5. Countdown Timer")
            print("6. Back to Main Menu")

            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':

                current_time = datetime.datetime.now()
                print("Current Date and Time:",
                      current_time.strftime("%Y-%m-%d %H:%M:%S"))

            elif sub_choice == '2':

                date1 = input("Enter the first date (YYYY-MM-DD): ")
                date2 = input("Enter the second date (YYYY-MM-DD): ")

                try:
                    date1 = datetime.datetime.strptime(date1, "%Y-%m-%d")
                    date2 = datetime.datetime.strptime(date2, "%Y-%m-%d")

                    difference = abs((date2 - date1).days)

                    print("Difference:", difference, "days")

                except ValueError:
                    print("Invalid date! Use YYYY-MM-DD.")

            elif sub_choice == '3':

                date = input("Enter date (YYYY-MM-DD): ")

                try:
                    date = datetime.datetime.strptime(date, "%Y-%m-%d")

                    print("Formatted Date:",
                          date.strftime("%d-%m-%Y"))

                except ValueError:
                    print("Invalid date!")

            elif sub_choice == '4':

                input("Press Enter to start stopwatch...")
                start = time.time()

                input("Press Enter to stop stopwatch...")
                end = time.time()

                print("Elapsed Time:", round(end - start, 2), "seconds")

            elif sub_choice == '5':

                seconds = int(input("Enter countdown seconds: "))

                while seconds > 0:
                    print("Time Remaining:", seconds)
                    time.sleep(1)
                    seconds -= 1

                print("Time's Up!")

            elif sub_choice == '6':
                break

            else:
                print("Invalid choice!")

    # MATHEMATICAL OPERATIONS

    elif choice == '2':

        while True:

            print("\nMathematical Operations:")
            print("1. Calculate Factorial")
            print("2. Solve Compound Interest")
            print("3. Trigonometric Calculations")
            print("4. Area of Geometric Shapes")
            print("5. Back to Main Menu")

            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':

                number = int(input("Enter a number: "))

                if number < 0:
                    print("Factorial not possible for negative numbers.")
                else:
                    print("Factorial:", math.factorial(number))

            elif sub_choice == '2':

                principal = float(input("Enter principal amount: "))
                rate = float(input("Enter rate of interest (in %): "))
                years = float(input("Enter time (in years): "))

                amount = principal * (1 + rate / 100) ** years

                print("Compound Interest:", round(amount - principal, 2))

            elif sub_choice == '3':

                angle = float(input("Enter angle in degrees: "))
                radians = math.radians(angle)

                print("Sin:", round(math.sin(radians), 4))
                print("Cos:", round(math.cos(radians), 4))
                print("Tan:", round(math.tan(radians), 4))

            elif sub_choice == '4':

                radius = float(input("Enter radius: "))

                area = math.pi * radius ** 2

                print("Area of Circle:", round(area, 2))

            elif sub_choice == '5':
                break

            else:
                print("Invalid choice!")

    # RANDOM DATA GENERATION

    elif choice == '3':

        while True:

            print("\nRandom Data Generation:")
            print("1. Generate Random Number")
            print("2. Generate Random List")
            print("3. Create Random Password")
            print("4. Generate Random OTP")
            print("5. Back to Main Menu")

            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':

                start = int(input("Enter starting number: "))
                end = int(input("Enter ending number: "))

                print("Random Number:", random.randint(start, end))

            elif sub_choice == '2':

                size = int(input("Enter list size: "))
                start = int(input("Enter minimum number: "))
                end = int(input("Enter maximum number: "))

                numbers = [random.randint(start, end) for i in range(size)]

                print("Random List:", numbers)

            elif sub_choice == '3':

                length = int(input("Enter password length: "))

                characters = string.ascii_letters + string.digits + string.punctuation

                password = ''.join(
                    random.choice(characters) for i in range(length)
                )

                print("Generated Password:", password)

            elif sub_choice == '4':

                otp = random.randint(100000, 999999)

                print("Generated OTP:", otp)

            elif sub_choice == '5':
                break

            else:
                print("Invalid choice!")

    # UUID GENERATION

    elif choice == '4':

        unique_id = uuid.uuid4()

        print("\nGenerate Unique Identifiers:")
        print("Generated UUID:", unique_id)

    # FILE OPERATIONS - CUSTOM MODULE

    elif choice == '5':

        while True:

            print("\nFile Operations:")
            print("1. Create a new file")
            print("2. Write to a file")
            print("3. Read from a file")
            print("4. Append to a file")
            print("5. Back to Main Menu")

            sub_choice = input("Enter your choice: ")

            if sub_choice == '1':
                file_operations.create_file()

            elif sub_choice == '2':
                file_operations.write_file()

            elif sub_choice == '3':
                file_operations.read_file()

            elif sub_choice == '4':
                file_operations.append_file()

            elif sub_choice == '5':
                break

            else:
                print("Invalid choice!")

    # MODULE ATTRIBUTES

    elif choice == '6':

        module_name = input("Enter module name to explore: ")

        modules = {
            "math": math,
            "random": random,
            "datetime": datetime,
            "time": time,
            "string": string,
            "uuid": uuid
        }

        if module_name in modules:

            print("Available Attributes in", module_name, "module:")
            print(dir(modules[module_name]))

        else:
            print("Module not found in available modules!")

    # EXIT

    elif choice == '7':

        print("==============================")
        print("Thank you for using the Multi-Utility Toolkit!")
        print("==============================")
        break

    else:
        print("Invalid choice! Please enter 1-7.")

