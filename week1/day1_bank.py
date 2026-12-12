balance = 5000

def get_amount():
    while True:
        try:
            amount = float(input("Enter the amount: "))
            return amount
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
while True:
    choice = input("Enter your choice (1: Deposit, 2: Withdraw, 3: Check Balance, 4: Exit): ")

    if choice == "1":
        amount = get_amount()
        if amount > 0:
            balance += amount
            print(f"Deposited: {amount}. New balance: {balance}")
        else:
            print("Invalid amount")

    elif choice == "2":
        amount = get_amount()
        if amount <= 0:
            print("Amount must be greater than 0")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print(f"Withdrew: {amount}. New balance: {balance}")

    elif choice == "3":
        print(f"Current balance: {balance}")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Enter a valid choice")