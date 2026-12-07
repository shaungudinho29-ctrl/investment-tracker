# ============================================================
#              INDIAN STOCK PORTFOLIO TRACKER
# ============================================================

stock_prices = {
    "ADANIENT": 2859.10,
    "AXISBANK": 1253.55,
    "BEL": 413.30,
    "HDFCBANK": 709.00,
    "RELIANCE": 1285.00
}

stock_names = {
    "ADANIENT": "Adani Enterprises",
    "AXISBANK": "Axis Bank",
    "BEL": "Bharat Electronics",
    "HDFCBANK": "HDFC Bank",
    "RELIANCE": "Reliance Industries"
}

total_investment = 0
portfolio = {}

print("\n" + "=" * 55)
print("           INDIAN STOCK PORTFOLIO TRACKER")
print("=" * 55)

print("\nAvailable Stocks:")
print("-" * 55)

for symbol, name in stock_names.items():
    print(f"{symbol:<12} | {name:<25} | ₹{stock_prices[symbol]:,.2f}")

print("-" * 55)
print("Enter 'DONE' when you have finished adding stocks.")

# ------------------------------------------------------------
# Take user input
# ------------------------------------------------------------

while True:

    stock = input("\nEnter stock symbol: ").strip().upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not available. Please choose from the list.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            continue

    except ValueError:
        print("❌ Please enter a valid number.")
        continue

    price = stock_prices[stock]
    investment = price * quantity

    # If stock already exists, add the quantity
    if stock in portfolio:
        portfolio[stock] += quantity
    else:
        portfolio[stock] = quantity

    total_investment += investment

    print("\n" + "-" * 55)
    print("STOCK ADDED SUCCESSFULLY")
    print("-" * 55)
    print(f"Stock       : {stock_names[stock]}")
    print(f"Symbol      : {stock}")
    print(f"Quantity    : {quantity} shares")
    print(f"Market Price: ₹{price:,.2f}")
    print(f"Investment  : ₹{investment:,.2f}")
    print("-" * 55)


# ------------------------------------------------------------
# Portfolio Summary
# ------------------------------------------------------------

print("\n\n" + "=" * 65)
print("                    PORTFOLIO SUMMARY")
print("=" * 65)

if len(portfolio) == 0:

    print("\nNo stocks were added to the portfolio.")

else:

    print(
        f"{'Stock':<12}"
        f"{'Shares':>10}"
        f"{'Price':>15}"
        f"{'Investment':>20}"
    )

    print("-" * 65)

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        print(
            f"{stock:<12}"
            f"{quantity:>10}"
            f"₹{price:>13,.2f}"
            f"₹{investment:>18,.2f}"
        )

    print("-" * 65)

    print(
        f"{'TOTAL INVESTMENT':<37}"
        f"₹{total_investment:>18,.2f}"
    )

    print("=" * 65)


# ------------------------------------------------------------
# Save portfolio to a text file
# ------------------------------------------------------------

with open("portfolio.txt", "w") as file:

    file.write("INDIAN STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 65 + "\n\n")

    file.write(
        f"{'Stock':<12}"
        f"{'Shares':>10}"
        f"{'Price':>15}"
        f"{'Investment':>20}\n"
    )

    file.write("-" * 65 + "\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock:<12}"
            f"{quantity:>10}"
            f"₹{price:>13,.2f}"
            f"₹{investment:>18,.2f}\n"
        )

    file.write("-" * 65 + "\n")

    file.write(
        f"{'TOTAL INVESTMENT':<37}"
        f"₹{total_investment:>18,.2f}\n"
    )

    file.write("\nPrices updated: 31 August 2026\n")

print("\n✅ Portfolio saved successfully to portfolio.txt")
print("Thank you for using Indian Stock Portfolio Tracker!")