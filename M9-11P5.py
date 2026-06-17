# Problem 5 
# A function computes and returns both the discount amount and the discounted price.

# Function
def compute_discount(qty, price, discount_rate):
    ext_price = qty * price
    discount_amount = ext_price * discount_rate
    discounted_price = ext_price - discount_amount
    return discount_amount, discounted_price

response = input("Do you want to enter an item?: ")

while response == "Yes":
    qty = float(input("Enter quantity: "))
    price = float(input("Enter unit price: $"))
    discount_rate = float(input("Enter discount rate: "))
    discount_amount, discounted_price = compute_discount(qty, price, discount_rate)
    
    print("Quantity:", qty)
    print("Unit Price: $", price)
    print("Discount Amount: $", round(discount_amount, 2))
    print("Discounted Price: $", round(discounted_price, 2))
    print()
    response = input("Do you want to enter another item?")
