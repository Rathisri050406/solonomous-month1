from decimal import Decimal


def add_transaction(transactions, kind, amount, category, date):
    if kind not in ("income", "expense"):
        raise ValueError("Kind must be income or expense")
    if not isinstance(amount, Decimal):
        raise ValueError("Amount must be a Decimal instance")
    if amount <= 0:
        raise ValueError("Amount must be greater than 0")
    if category.strip() == "":
        raise ValueError("Category cannot be empty")
    transaction = {
        "kind": kind,
        "amount": amount,
        "category": category,
        "date": date
    }
    transactions.append(transaction)