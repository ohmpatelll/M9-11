# Problem 3
# The user enter a last name, month, and sales figure in a loop.
# A function determines the forecast percent based on the quarter and returns next month's projected sales.

# Function
def compute_forecast(month, sales):
    if month in ("Jan", "Feb", "Mar"):
        forecast_pct = 0.10
    elif month in ("Apr", "May", "Jun"):
        forecast_pct = 0.15
    elif month in ("Jul", "Aug", "Sep"):
        forecast_pct = 0.20
    else:
        forecast_pct = 0.25
    
    next_month_sales = sales * (1 + forecast_pct)
    return next_month_sales

count=0
response = input("Do you want to enter sales data?: ")

while response == "Yes":
    # Collect salesperson data
    last_name = input("Enter last name: ")
    month = input("Enter month: ")
    sales = float(input("Enter sales: $"))
    next_sales = compute_forecast(month, sales)
    
    count=count+1
    # Result
    print("Name:", last_name)
    print("Month:", month)
    print("Current Sales: $", sales)
    print("Next Month Forecast: $", round(next_sales, 2))
    print()

    response = input("Do you want to enter another record?: ")

# Count
print("Total Records Entered:", count)
