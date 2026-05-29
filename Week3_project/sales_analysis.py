import pandas as pd

# Load CSV File
df = pd.read_csv("sales_data.csv")

# Show first rows
print(df.head())

# Dataset Shape
print("Shape:", df.shape)

# Missing values
print(df.isnull().sum())

# Total Revenue
total = df["Total_Sales"].sum()

# Average Sales
average = df["Total_Sales"].mean()

# Highest Sales
highest = df["Total_Sales"].max()

# Lowest Sales
lowest = df["Total_Sales"].min()

# Best Selling Product
best_product = df.groupby("Product")["Quantity"].sum().idxmax()

# Final Report
print("\n----- SALES REPORT -----")

print("Total Revenue:", total)
print("Average Sales:", average)
print("Highest Sales:", highest)
print("Lowest Sales:", lowest)
print("Best Selling Product:", best_product)
