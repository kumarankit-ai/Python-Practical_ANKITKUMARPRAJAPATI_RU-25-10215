# Ankit Kumar Prajapati
# ERP - RU-25-10215

import pandas as pd
import numpy as np

# Create sample sales dataset
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop",
                "Mobile", "Tablet", "Laptop"],
    "Quantity": [2, 5, 3, 2, 4, np.nan, 1],
    "Price": [50000, 15000, 20000, 50000,
              15000, 20000, np.nan],
    "Region": ["North", "South", "East", "North",
               "South", "West", "East"]
}

df = pd.DataFrame(data)

print("--- Original Sales Data ---")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Fill missing values
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].mean())
df["Price"] = df["Price"].fillna(df["Price"].mean())

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\n--- Cleaned Sales Data ---")
print(df)

# Demonstrate loc and iloc
print("\nUsing loc:")
print(df.loc[0])

print("\nUsing iloc:")
print(df.iloc[0:3])

# Group sales by region
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Filter records
print("\nSales Greater Than 50000:")
print(df[df["Total_Sales"] > 50000])

# Export cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned data saved to cleaned_sales.csv")