# Problem 1 
# The user enter quantities and prices in a loop controlled by a sentinel value.
# A function then computes the extended price and applies a discount.
# Then displays each result and sums all extended prices.

#Function 
def compute_extended_price(qty, unit_price):
    ext_price = qty * unit_price
    # Apply 10% discount
    if ext_price > 10000.00:
        ext_price = ext_price * 0.90

    return ext_price
total_ext_price = 0.0

response = input("Do you want to enter an item?: ")

while response == "Yes":

    # Collect quantity and price 
    qty = float(input("Enter quantity: "))
    unit_price = float(input("Enter unit price: $"))

    # Compute extended price
    ext_price = compute_extended_price(qty, unit_price)

    #Total extended price
    total_ext_price = total_ext_price + ext_price

    # Display results
    print("Quantity:", qty)
    print("Unit Price: $", unit_price)
    print("Extended Price: $", ext_price)
    print()

    
    response = input("Do you want to enter another item?: ")

# Display total
print("Total Extended Price: $", total_ext_price)
