# Simple ATM Simulator

# Pre-set user PIN and balance
correct_pin = "1234"
balance = 1000.0
attempts = 3

# PIN Verification
while attempts > 0:
    pin = input("Please enter your PIN: ")

    if pin == correct_pin:
        print("PIN accepted. Welcome!\n")

        # ATM Menu Loop
        while True:
            print("\n===== ATM MENU =====")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            
            choice = input("Choose an option (1-4): ")

            # Check Balance
            if choice == "1":
                print(f"\nYour current balance is: R{balance:.2f}")

            # Deposit Money
            elif choice == "2":
                amount = float(input("Enter amount to deposit: R"))
                if amount > 0:
                    balance += amount
                    print(f"Deposit successful! New balance: R{balance:.2f}")
                else:
                    print("Invalid deposit amount.")

            # Withdraw Money
            elif choice == "3":
                amount = float(input("Enter amount to withdraw: R"))
                if amount > balance:
                    print("Insufficient funds!")
                elif amount <= 0:
                    print("Invalid withdrawal amount.")
                else:
                    balance -= amount
                    print(f"Withdrawal successful! New balance: R{balance:.2f}")

            # Exit Program
            elif choice == "4":
                print("Thank you for using the ATM. Goodbye!")
                break

            else:
                print("Invalid choice. Please choose 1–4.")

        break

    else:
        attempts -= 1
        print(f"Wrong PIN. Attempts left: {attempts}")

# If user fails all attempts
if attempts == 0:
    print("Your card has been blocked due to too many incorrect attempts.")