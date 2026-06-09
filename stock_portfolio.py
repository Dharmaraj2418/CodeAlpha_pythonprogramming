stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 200
}

total_investment = 0

print("📈 Stock Portfolio Tracker")

while True:
    stock = input("Enter stock name (or type 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock} Investment Value = ${investment}")
    else:
        print("Stock not available.")

print("\n💰 Total Investment Value = $", total_investment)

# Save result to file
file = open("portfolio.txt", "w")
file.write(f"Total Investment Value = ${total_investment}")
file.close()

print("Result saved in portfolio.txt")
