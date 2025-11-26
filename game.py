import random  # to generate a random number

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 0 and 10.")

    # Random number selection
    secret_number = random.randint(0, 10)
    
    while True:
        try:
            # Get user input
            user_guess = int(input("Enter your guess (0–10): "))
            
            # Check range validity
            if user_guess < 0 or user_guess > 10:
                print("Please enter a number between 0 and 10.")
                continue
            
            # Decision making
            if user_guess == secret_number:
                print("Numbers Match! You guessed it right!")
                break
            elif user_guess > secret_number:
                print("Too high! Try again.")
            else:
                print("Too low! Try again.")
        
        except ValueError:
            # Error handling for non-integer input
            print("Invalid input! Please enter a valid number.")

# Run the function
number_guessing_game()