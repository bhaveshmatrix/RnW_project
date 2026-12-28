Data = []
print("Welcome to the Data Analyer and Transformer Program..!")

while True:
    print("Main menu: ")
    print("1. Input Data")
    print("2. Display Data Summary")
    print("3. Calculate Factorial")
    print("4. Filter Data by threshold")
    print("5. Sort Data")
    print("6. Display Dataset Statistics")
    print("7. Exit program ")

    choice = input("Enter your choice (1-7): ")
    if choice == "1":
        print("Enter data for a 1d array (comma-separated): ")
        input_data = input()
        data = [int(x) for x in input_data.split(",")]

    elif choice == "2":
        if len(data) == 0:
            print("No Data Available..!")
            print("plz try again..!")
            continue 

        print("Data Summary:")
        print("Total Elements:", len(data))
        print("Minimum Value:", min(data))
        print("Maximum Value:", max(data))
        print("Sum of Elements:", sum(data))
        print("Average Value:", round(sum(data) / len(data), 2))

    elif choice == "3":
        if len(data) == 0:
            print("No Data Available..!")
            print("plz try again..!")
            continue

        num = int(input("Enter a number to calculate its factorial: "))
        factorial = 1
        for i in range(1, num + 1):
            factorial *= i
        print(f"Factorial of {num} is: {factorial}")

    elif choice == "4":
        if len(data) == 0:
            print("No Data Available..!")
            print("plz try again..!")
            continue

        threshold = int(input("Enter a threshold value: "))
        filtered_data = [x for x in data if x > threshold]
        print("Filtered Data:", filtered_data)
    elif choice == "5":
        if len(data) == 0:
            print("No Data Available..!")
            print("plz try again..!")
            continue

        print("1. Ascending")
        print("2. Descending")
        sort_choice = input("Enter your choice (1-2): ")

        if sort_choice == "1":
            sorted_data = sorted(data)
        elif sort_choice == "2":
            sorted_data = sorted(data, reverse=True)
        else:
            print("Invalid choice..!")
            continue

        print("Sorted Data:", sorted_data)
    elif choice == "6":
        if len(data) == 0:
            print("No Data Available..!")
            print("plz try again..!")
            continue

        print("Dataset Statistics:")
        print("Total Elements:", len(data))
        print("Minimum Value:", min(data))
        print("Maximum Value:", max(data))
        print("Sum of Elements:", sum(data))
        print("Average Value:", round(sum(data) / len(data), 2))                             

    elif choice == "7":
        print("Exiting the program. Goodbye!")
        break                    
