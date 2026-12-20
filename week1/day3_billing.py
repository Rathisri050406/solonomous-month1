def get_amount():
    while True:
        try:
            price = float(input("Enter the price of the item: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    while True:
        try:
            quantity = int(input("Enter the quantity of the item: "))
            if quantity <= 0:
                    raise ValueError("Quantity must be greater than 0")
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")
    while True:
        try:
            discount_percent = float(input("Enter the discount percentage: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    while True:
        try:
            tax_rate = float(input("Enter the tax rate percentage: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
    return price, quantity, discount_percent, tax_rate

def calculate_subtotal(price: float, quantity: int) -> float:
    return price * quantity
def apply_discount(subtotal: float, percent: float) -> float:
    if percent < 0 or percent > 100:
        raise ValueError("Discount percent must be between 0 and 100")
    discount_amount = subtotal * (percent / 100)
    final_total = subtotal - discount_amount
    return final_total
def calculate_tax(amount: float, rate: float) -> float:
    if rate < 0 or rate > 100:
        raise ValueError("Tax rate must be between 0 and 100")  
    tax_amount = amount * (rate / 100)
    return tax_amount
price, quantity, discount_percent, tax_rate = get_amount()
subtotal = calculate_subtotal(price, quantity)
discounted = apply_discount(subtotal, discount_percent)
tax = calculate_tax(discounted, tax_rate)
final_bill = discounted + tax
print(f"Subtotal: {subtotal:.2f}")
print(f"Discounted Total: {discounted:.2f}")    
print(f"Tax Amount: {tax:.2f}")
print(f"Final Bill Amount: {final_bill:.2f}")

