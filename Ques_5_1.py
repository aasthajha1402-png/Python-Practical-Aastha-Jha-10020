# Name: Aastha Jha
# Roll Number: 10020
# Unit: 5
# Question Number: 5.1

import pandas as pd

# Creating Sales Dataset

data = {
    "Product": [
        "Laptop", "Mobile", "Tablet", "Laptop", "Mouse",
        "Keyboard", "Mobile", "Tablet", "Laptop", "Mouse",
        "Keyboard", "Mobile", "Laptop", "Tablet", "Mouse",
        "Keyboard"
    ],
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East",
        "West"
    ],
    "Category": [
        "Electronics", "Electronics", "Electronics",
        "Electronics", "Accessories", "Accessories",
        "Electronics", "Electronics", "Electronics",
        "Accessories", "Accessories", "Electronics",
        "Electronics", "Electronics", "Accessories",
        "Accessories"
    ],
    "Quantity": [
        2, 3, 1, None, 5, 4, 2, 3,
        1, 6, 4, 2, 3, 2, 5, 4
    ],
    "Price": [
        50000, 20000, 15000, 50000, 500,
        1000, 20000, None, 50000, 500,
        1000, 20000, 50000, 15000, 500, 1000
    ]
}

df = pd.DataFrame(data)

# Adding duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("Original Dataset:")
print(df)

# Removing duplicate rows
df = df.drop_duplicates()

# Handling missing values
df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Price"] = df["Price"].fillna(
    df["Price"].median()
)

# Creating Total Sales Series
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("\nCleaned Dataset:")
print(df)

# Series Arithmetic and Data Alignment
series1 = pd.Series([10, 20, 30], index=["A", "B", "C"])
series2 = pd.Series([5, 10, 15], index=["A", "B", "D"])

print("\nSeries Addition:")
print(series1 + series2)

# Using loc and iloc
print("\nUsing loc:")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:3])

# GroupBy Analysis
print("\nSales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

print("\nSales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical Description
print("\nStatistical Description:")
print(df.describe())

# Filtering Sales
print("\nSales above 50000:")
print(df[df["Total_Sales"] > 50000])

# Saving Cleaned Dataset
df.to_csv("cleaned_sales.csv", index=False)

print("\nCleaned sales data saved successfully!")