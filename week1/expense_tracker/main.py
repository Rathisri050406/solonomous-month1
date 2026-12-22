
from decimal import Decimal
from datetime import datetime


# Stage 1: Add Transaction
def add_transaction(transactions):
    print("\n--- Add Transaction ---")

    transaction_type = input("Enter type (income/expense): ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid transaction type!")
        return

    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        amount = Decimal(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except:
        print("Please enter a valid amount.")
        return

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format!")
        return

    transaction = {
        "type": transaction_type,
        "category": category,
        "description": description,
        "amount": amount,
        "date": date
    }

    transactions.append(transaction)
    print("Transaction added successfully!")


# Stage 2: Calculate Balance
def calculate_balance(transactions):
    total_income = Decimal("0")
    total_expense = Decimal("0")

    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]

        elif transaction["type"] == "expense":
            total_expense += transaction["amount"]

    balance = total_income - total_expense

    return total_income, total_expense, balance


# Stage 2: Monthly Total
def monthly_total(transactions, month, year):
    total_income = Decimal("0")
    total_expense = Decimal("0")

    for transaction in transactions:
        transaction_date = datetime.strptime(
            transaction["date"], "%Y-%m-%d"
        )

        if transaction_date.month == month and transaction_date.year == year:

            if transaction["type"] == "income":
                total_income += transaction["amount"]

            elif transaction["type"] == "expense":
                total_expense += transaction["amount"]

    return total_income, total_expense


# Stage 3: Search Transactions
def search_transactions(transactions, keyword):
    results = []

    keyword = keyword.lower()

    for transaction in transactions:
        searchable_text = (
            str(transaction.get("type", "")) + " " +
            str(transaction.get("category", "")) + " " +
            str(transaction.get("description", "")) + " " +
            str(transaction.get("date", ""))
        ).lower()

        if keyword in searchable_text:
            results.append(transaction)

    return results


# Display Transactions
def display_transactions(transactions):
    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print("\n-----------------------")
        print("Type:", transaction["type"])
        print("Category:", transaction["category"])
        print("Description:", transaction["description"])
        print("Amount: Rs.", transaction["amount"])
        print("Date:", transaction["date"])


# Main Program
transactions = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Transaction")
    print("2. Calculate Balance")
    print("3. Monthly Total")
    print("4. Search Transactions")
    print("5. View All Transactions")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction(transactions)

    elif choice == "2":
        income, expense, balance = calculate_balance(transactions)

        print("\nTotal Income: Rs.", income)
        print("Total Expense: Rs.", expense)
        print("Current Balance: Rs.", balance)

    elif choice == "3":
        try:
            month = int(input("Enter month (1-12): "))
            year = int(input("Enter year: "))

            if not 1 <= month <= 12:
                print("Invalid month!")
                continue

            income, expense = monthly_total(
                transactions, month, year
            )

            print("\nMonthly Income: Rs.", income)
            print("Monthly Expense: Rs.", expense)
            print("Monthly Balance: Rs.", income - expense)

        except ValueError:
            print("Please enter valid numbers.")

    elif choice == "4":
        keyword = input("Enter search keyword: ")
        results = search_transactions(transactions, keyword)

        print("\n--- Search Results ---")
        display_transactions(results)

    elif choice == "5":
        print("\n--- All Transactions ---")
        display_transactions(transactions)

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
