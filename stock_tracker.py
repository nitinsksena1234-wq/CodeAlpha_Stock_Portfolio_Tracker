stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

total_investment = 0

print("====================================")
print("     STOCK PORTFOLIO TRACKER")
print("====================================")

while True:
    stock = input("\nEnter Stock Symbol (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock not in stock_prices:
        print("Stock not available.")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    print(f"Investment in {stock}: ${investment}")

    choice = input("\nDo you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n====================================")
print(f"Total Investment Value: ${total_investment}")
print("====================================")

with open("investment_report.txt", "w") as file:
    file.write("Stock Portfolio Report\n")
    file.write("-------------------------\n")
    file.write(f"Total Investment: ${total_investment}")

print("Report saved as investment_report.txt")