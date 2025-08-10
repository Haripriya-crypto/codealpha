# Step 1: Hardcoded stock prices
stock_prices = {
    "AAPL": 180,  # Apple
    "TSLA": 250,  # Tesla
    "GOOG": 140,  # Google
    "MSFT": 330   # Microsoft
}

# Step 2: Ask user how many stocks they want to enter
num_stocks = int(input("Enter number of different stocks you own: "))

# Step 3: Track total investment
total_investment = 0
portfolio_data = []  # To store for file saving

for i in range(num_stocks):
    stock_name = input(f"Enter stock name #{i+1} (e.g., AAPL, TSLA): ").upper()
    quantity = int(input(f"Enter quantity of {stock_name}: "))
    
    if stock_name in stock_prices:
        price = stock_prices[stock_name]
        value = quantity * price
        total_investment += value
        print(f"{stock_name}: {quantity} × ${price} = ${value}")
        
        # Save each entry for later writing
        portfolio_data.append([stock_name, quantity, price, value])
    else:
        print(f"❌ Stock '{stock_name}' not found in our price list.")

# Step 4: Display total investment
print("\n💰 Total Investment Value:", total_investment)

# Step 5 (Optional): Save to file
save_choice = input("Do you want to save this portfolio? (yes/no): ").lower()
if save_choice == "yes":
    filename = "portfolio.csv"  # Could be .txt
    with open(filename, "w") as file:
        file.write("Stock,Quantity,Price,Value\n")
        for data in portfolio_data:
            file.write(f"{data[0]},{data[1]},{data[2]},{data[3]}\n")
    print(f"✅ Portfolio saved to {filename}")
