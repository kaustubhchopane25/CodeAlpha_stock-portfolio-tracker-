# Step 1: Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

portfolio = {}
total_investment = 0

print("Stock Portfolio Tracker")
print("Available stocks:", stock_prices.keys())

# Step 2: Taking user input
while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()
    
    if stock == "DONE":
        break
    
    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[stock] = quantity
    else:
        print("Stock not available!")

# Step 3: Calculate total investment
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    print(f"{stock}: {quantity} shares × ${price} = ${investment}")

print("\nTotal Investment Value =", total_investment)

# Step 4: Save result to file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    for stock, quantity in portfolio.items():
        file.write(f"{stock} : {quantity} shares\n")
    file.write(f"Total Investment = {total_investment}")

print("Portfolio saved to portfolio.txt")