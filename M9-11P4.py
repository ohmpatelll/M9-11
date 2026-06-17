# Problem 4
# Prompts the user to enter make, model, EV code, and MSRP in a loop.
# A function applies a model-based or EV-based discount then addssales tax and returns the final price.

# Function
def compute_out_the_door(msrp, make, model, ev_code):
    if make == "Honda" and model == "Accord":
        discount_pct = 0.10
    elif make == "Toyota" and model == "Rav4":
        discount_pct = 0.15
    elif ev_code == "Y":
        discount_pct = 0.30
    else:
        discount_pct = 0.05

    # Apply discount
    discounted_price = msrp - (msrp * discount_pct)
    final_price = discounted_price * 1.07

    return final_price

total_msrp = 0.0
total_final_price = 0.0

response = input("Do you want to enter a vehicle?: ")

while response == "Yes":

    # Collect data
    make = input("Enter make: ")
    model = input("Enter model: ")
    ev_code = input("Is this an electric vehicle? (Y or N): ")
    msrp = float(input("Enter MSRP: $"))

    final_price = compute_out_the_door(msrp, make, model, ev_code)

    total_msrp = total_msrp + msrp
    total_final_price = total_final_price + final_price

    # Result
    print("Make:", make, " Model:", model)
    print("MSRP: $", msrp)
    print("New MSRP: $", round(final_price, 2))
    print()
    response = input("Do you want to enter another vehicle?: ")


print("Total MSRP of all the cars: $", round(total_msrp, 2))
print("Total sales price of all the cars: $", round(total_final_price, 2))
