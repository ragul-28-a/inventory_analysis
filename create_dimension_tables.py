import pandas as pd
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Read cleaned dataset
df = pd.read_csv("output/clean_retail_inventory.csv", low_memory=False)

# ============================
# Stores Dimension
# ============================
stores = (
    df[["Store ID", "Region"]]
    .drop_duplicates(subset=["Store ID"])
    .rename(columns={"Store ID": "Store_ID"})
)

stores.to_csv("output/stores.csv", index=False)

# ============================
# Products Dimension
# ============================
products = (
    df[["Product ID", "Category"]]
    .drop_duplicates(subset=["Product ID"])
    .rename(columns={"Product ID": "Product_ID"})
)

products.to_csv("output/products.csv", index=False)

# ============================
# Sales Fact
# ============================
sales = pd.DataFrame({
    "Sale_ID": range(1, len(df) + 1),
    "Store_ID": df["Store ID"],
    "Product_ID": df["Product ID"],
    "Date": df["Date"],
    "Units_Sold": df["Units_Sold"],
    "Price": df["Price"],
    "Discount": df["Discount"]
})

sales.to_csv("output/sales.csv", index=False)

# ============================
# Inventory Fact
# ============================
inventory = pd.DataFrame({
    "Inventory_ID": range(1, len(df) + 1),
    "Store_ID": df["Store ID"],
    "Product_ID": df["Product ID"],
    "Date": df["Date"],
    "Inventory_Level": df["Inventory_Level"],
    "Units_Ordered": df["Units_Ordered"]
})

inventory.to_csv("output/inventory.csv", index=False)

# ============================
# Demand Forecast Fact
# ============================
forecast = pd.DataFrame({
    "Forecast_ID": range(1, len(df) + 1),
    "Store_ID": df["Store ID"],
    "Product_ID": df["Product ID"],
    "Date": df["Date"],
    "Demand_Forecast": df["Demand_Forecast"]
})

forecast.to_csv("output/demand_forecast.csv", index=False)

# ============================
# Market Conditions
# ============================
market = pd.DataFrame({
    "Condition_ID": range(1, len(df) + 1),
    "Date": df["Date"],
    "Weather_Condition": df["Weather_Condition"],
    "Holiday_Promotion": df["Holiday_Promotion"],
    "Competitor_Pricing": df["Competitor_Pricing"],
    "Seasonality": df["Seasonality"]
})

market.to_csv("output/market_conditions.csv", index=False)

print("=" * 60)
print("CSV Files Created Successfully")
print("=" * 60)

print("Stores :", len(stores))
print("Products :", len(products))
print("Sales :", len(sales))
print("Inventory :", len(inventory))
print("Demand Forecast :", len(forecast))
print("Market Conditions :", len(market))