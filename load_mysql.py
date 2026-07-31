import pandas as pd
from sqlalchemy import create_engine

# -----------------------------------------
# MySQL Connection
# -----------------------------------------

username = "root"
password = "ragul2005"
host = "localhost"
port = "3306"
database = "mydb"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}:{port}/{database}"
)

print("=" * 60)
print("CONNECTED TO MYSQL")
print("=" * 60)

# -----------------------------------------
# Read CSV Files
# -----------------------------------------

stores = pd.read_csv("output/stores.csv")
products = pd.read_csv("output/products.csv")
sales = pd.read_csv("output/sales.csv")
inventory = pd.read_csv("output/inventory.csv")
forecast = pd.read_csv("output/demand_forecast.csv")
market = pd.read_csv("output/market_conditions.csv")

# -----------------------------------------
# Convert Date columns
# -----------------------------------------

sales["Date"] = pd.to_datetime(sales["Date"]).dt.date
inventory["Date"] = pd.to_datetime(inventory["Date"]).dt.date
forecast["Date"] = pd.to_datetime(forecast["Date"]).dt.date
market["Date"] = pd.to_datetime(market["Date"]).dt.date

# -----------------------------------------
# Load Tables
# -----------------------------------------

print("Loading Stores...")
stores.to_sql("stores", engine, if_exists="append", index=False)

print("Loading Products...")
products.to_sql("products", engine, if_exists="append", index=False)

print("Loading Sales...")
sales.to_sql("sales", engine, if_exists="append", index=False)

print("Loading Inventory...")
inventory.to_sql("inventory", engine, if_exists="append", index=False)

print("Loading Demand Forecast...")
forecast.to_sql("demand_forecast", engine, if_exists="append", index=False)

print("Loading Market Conditions...")
market.to_sql("market_conditions", engine, if_exists="append", index=False)

print("=" * 60)
print("ALL TABLES LOADED SUCCESSFULLY")
print("=" * 60)