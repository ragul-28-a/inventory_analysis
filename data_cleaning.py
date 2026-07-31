# ============================================
# Project : Retail Inventory Analytics
# File    : 02_data_cleaning.py
# ============================================

import pandas as pd

# --------------------------------------------
# Step 1 : Read Dataset
# --------------------------------------------

file_path = "dataset/inventory_dataset.csv"

df = pd.read_csv(file_path)

print("="*60)
print("DATA CLEANING PROCESS STARTED")
print("="*60)

# --------------------------------------------
# Step 2 : Dataset Shape
# --------------------------------------------

print("\nOriginal Shape :", df.shape)

# --------------------------------------------
# Step 3 : Missing Values
# --------------------------------------------

print("\nMissing Values")
print("-"*40)

print(df.isnull().sum())

# --------------------------------------------
# Step 4 : Duplicate Rows
# --------------------------------------------

duplicates = df.duplicated().sum()

print("\nDuplicate Rows :", duplicates)

if duplicates > 0:
    df = df.drop_duplicates()
    print("Duplicate rows removed.")
else:
    print("No duplicate rows found.")

# --------------------------------------------
# Step 5 : Convert Date Column
# --------------------------------------------

df["Date"] = pd.to_datetime(df["Date"])

print("\nDate column converted successfully.")

# --------------------------------------------
# Step 6 : Check Data Types
# --------------------------------------------

print("\nData Types")
print("-"*40)

print(df.dtypes)

# --------------------------------------------
# Step 7 : Negative Value Check
# --------------------------------------------

numeric_columns = [
    "Inventory_Level",
    "Units_Sold",
    "Units_Ordered",
    "Demand_Forecast",
    "Price",
    "Discount",
    "Competitor_Pricing"
]

print("\nNegative Value Report")
print("-"*40)

for col in numeric_columns:

    negative_count = (df[col] < 0).sum()

    print(f"{col:<25} : {negative_count}")

# --------------------------------------------
# Step 8 : Standardize Text Columns
# --------------------------------------------

text_columns = [
    "Category",
    "Region",
    "Weather_Condition",
    "Holiday_Promotion",
    "Seasonality"
]

for col in text_columns:
    df[col] = df[col].astype(str).str.strip()

print("\nText columns standardized.")

# --------------------------------------------
# Step 9 : Check Null Again
# --------------------------------------------

print("\nMissing Values After Cleaning")
print("-"*40)

print(df.isnull().sum())

# --------------------------------------------
# Step 10 : Final Shape
# --------------------------------------------

print("\nFinal Shape :", df.shape)

# --------------------------------------------
# Step 11 : Save Clean Dataset
# --------------------------------------------

output_path = "output/clean_retail_inventory.csv"

df.to_csv(output_path, index=False)

print("\nClean dataset saved successfully.")

print(output_path)

print("\nETL Cleaning Completed Successfully.")