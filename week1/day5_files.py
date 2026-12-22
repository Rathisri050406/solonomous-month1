expenses = [{"category": "Food", "amount": 200}, {"category": "Transport", "amount": 100}, {"category": "Books", "amount": 300}]
import csv
with open("expenses.csv", "w", newline="") as csvfile:
    fieldnames = ["category", "amount"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for expense in expenses:
        writer.writerow(expense)
with open("expenses.csv", "r") as csvfile:
    reader = csv.DictReader(csvfile)
    total_amount = 0
    for row in reader:
        print(row)
        total_amount += int(row["amount"])
print("Total Amount:", total_amount)
import json


with open("expenses.json", "w") as file:
    json.dump(expenses, file)

with open("expenses.json", "r") as file:
    data = json.load(file)
    for item in data:
        print(item["category"], item["amount"])

with open("expenses.txt", "w") as file:
    file.write("Food 200\n")
    file.write("Transport 100\n")
    file.write("Entertainment 150\n")
with open("expenses.txt", "r") as file:
    for line in file:
        print(line.strip())
with open("expenses.txt", "a") as file:
    file.write("Snacks 50\n")
print("\nUpdated Expenses:\n")
with open("expenses.txt", "r") as file:
    for line in file:
        print(line.strip())
def read_expenses(filename):
    try:
        with open(filename, "r") as file:
            return file.readlines()
    except FileNotFoundError:
        return []
print(read_expenses("expenses.txt"))   # lines list
print(read_expenses("nothing.txt"))    # []
