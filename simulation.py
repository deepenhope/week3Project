# Define the correct username and password
correct_username = "admin"
correct_password = "password123"
max_attempts = 3

# Loop through the attempts
for attempt in range(max_attempts):
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("Login successful!")
        break # Exit the loop if successful
    else:
        remaining_attempts = max_attempts - (attempt + 1)
        if remaining_attempts > 0:
            print(f"Invalid credentials. {remaining_attempts} attempts remaining.")
        else:
            print("Maximum attempts reached. Account locked.")