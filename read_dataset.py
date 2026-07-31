# ============================================
# Project : Retail Inventory Analytics
# File    : 01_read_dataset.py
# Author  : Ragul
# ============================================

import pandas as pd

# -----------------------------
# Step 1 : Read CSV File
# -----------------------------
file_path = "dataset/inventory_dataset.csv"

df = pd.read_csv(file_path)

# -----------------------------
# Step 2 : Display First 5 Rows
# -----------------------------
print("=" * 60)
print("FIRST 5 RECORDS")
print("=" * 60)

print(df.head())

# -----------------------------
# Step 3 : Display Last 5 Rows
# -----------------------------
print("\n" + "=" * 60)
print("LAST 5 RECORDS")
print("=" * 60)

print(df.tail())

# -----------------------------
# Step 4 : Dataset Shape
# -----------------------------
print("\n" + "=" * 60)
print("DATASET SHAPE")
print("=" * 60)

print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# -----------------------------
# Step 5 : Column Names
# -----------------------------
print("\n" + "=" * 60)
print("COLUMN NAMES")
print("=" * 60)

print(df.columns.tolist())

# -----------------------------
# Step 6 : Data Types
# -----------------------------
print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)

print(df.dtypes)

# -----------------------------
# Step 7 : Dataset Information
# -----------------------------
print("\n" + "=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

print(df.info())

# -----------------------------
# Step 8 : Statistical Summary
# -----------------------------
print("\n" + "=" * 60)
print("NUMERICAL SUMMARY")
print("=" * 60)

print(df.describe())

# -----------------------------
# Step 9 : Missing Values
# -----------------------------
print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

print(df.isnull().sum())

# -----------------------------
# Step 10 : Duplicate Records
# -----------------------------
print("\n" + "=" * 60)
print("DUPLICATE RECORDS")
print("=" * 60)

duplicates = df.duplicated().sum()

print(f"Duplicate Rows : {duplicates}")

# -----------------------------
# Step 11 : Display Sample Rows
# -----------------------------
print("\n" + "=" * 60)
print("RANDOM SAMPLE")
print("=" * 60)

print(df.sample(5))

print("\nDataset Loaded Successfully.")