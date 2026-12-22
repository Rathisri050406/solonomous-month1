def deposit(balance, amount):
    if amount <= 0:
        raise ValueError("Deposit amount must be greater than 0")
    return balance + amount
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than 0")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount
