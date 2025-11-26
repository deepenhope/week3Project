try:
    # Take integer input from the user
    number = int(input("Enter an integer: "))

    # Check if the number is even or odd
    if number % 2 == 0:
        print(f"The number {number} is even.")
    else:
        print(f"The number {number} is odd.")

except ValueError:
    # Handle the error if the user enters a non-integer value
    print("Error: Invalid input. Please enter a valid integer.")