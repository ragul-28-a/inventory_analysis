import pandas as pd
import os

print("=" * 60)
print("CREATING FACT TABLES")
print("=" * 60)

# Read cleaned dataset
file_path = "output/clean_retail_inventory.csv"
df = pd.read_csv(file_path, low_memory=False)

# Remove unwanted columns
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# Standardize column names
df.columns = (
    df.columns
      .str.strip()
      .str.replace(" ", "_", regex=False)
      .str.replace("/", "_", regex=False)
)

# Create output folder
os.makedirs("output", exist_ok=True)

# =====================================================
# SALES TABLE
# =====================================================

sales = df[
    [
        "Date",
        "Store_ID",
        "Product_ID",
        "Units_Sold",
        "Price",
        "Discount",
    ]
].copy()

sales.insert(
    0,
    "Sale_ID",
    range(1, len(sales) + 1)
)

sales.to_csv("output/sales.csv", index=False)

# =====================================================
# INVENTORY TABLE
# =====================================================

inventory = df[
    [
        "Date",
        "Store_ID",
        "Product_ID",
        "Inventory_Level",
        "Units_Ordered",
    ]
].copy()

inventory.insert(
    0,
    "Inventory_ID",
    range(1, len(inventory) + 1)
)

inventory.to_csv("output/inventory.csv", index=False)

# =====================================================
# DEMAND FORECAST TABLE
# =====================================================

forecast = df[
    [
        "Date",
        "Store_ID",
        "Product_ID",
        "Demand_Forecast",
    ]
].copy()

forecast.insert(
    0,
    "Forecast_ID",
    range(1, len(forecast) + 1)
)

forecast.to_csv("output/demand_forecast.csv", index=False)

# =====================================================
# MARKET CONDITIONS TABLE
# =====================================================

market = df[
    [
        "Date",
        "Weather_Condition",
        "Holiday_Promotion",
        "Competitor_Pricing",
        "Seasonality",
    ]
].copy()

market = market.drop_duplicates().reset_index(drop=True)

market.insert(
    0,
    "Condition_ID",
    range(1, len(market) + 1)
)

market.to_csv("output/market_conditions.csv", index=False)

print("\nSales Records :", len(sales))
print("Inventory Records :", len(inventory))
print("Forecast Records :", len(forecast))
print("Market Condition Records :", len(market))

print("\nFact tables created successfully.")