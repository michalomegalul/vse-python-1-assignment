import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv('sales_data.txt') # csv reader with txt file is diabolical

# Validate columns
required_columns = ["Product", "Price", "Quantity", "Date", "Tax"]
for column in required_columns:
    if column not in data.columns:
        raise NameError(f"Missing column: {column}")
    
# Convert "Price" and "Quantity" to numeric
data["Price"] = pd.to_numeric(data["Price"], errors='coerce')
data["Quantity"] = pd.to_numeric(data["Quantity"], errors='coerce')

# Calculate revenues
data["RevenueBeforeTax"] = (data["Price"] * data["Quantity"]).fillna(0).round(2)
data["RevenueAfterTax"] = (data["RevenueBeforeTax"] * (1 - data["Tax"])).fillna(0).round(2)

# Filter rows where RevenueBeforeTax > 100
filtered_data = data[data["RevenueBeforeTax"] > 100].copy()

# Convert product names to uppercase
filtered_data["Product"] = filtered_data["Product"].apply(lambda x: x.upper())

# Extract rows for "PRODUCT A"
product_a_data = filtered_data[filtered_data["Product"] == "PRODUCT A"].copy()

# Convert "Date" to datetime bo formating
product_a_data.loc[:, "Date"] = pd.to_datetime(product_a_data["Date"], errors='coerce')

# Plot
plt.style.use('dark_background')
plt.plot(product_a_data["Date"], product_a_data["Price"], marker='o')
plt.title("Development of Price for PRODUCT A Over Time")
plt.xlabel("Date")
plt.ylabel("Price")
plt.grid()
plt.savefig("product_a_price_development.png")