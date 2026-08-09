import pandas as pd

# Load the sales data
df = pd.read_csv("data/sales.csv")

# Calculate total sales
df["Total_Sales"] = df["Quantity"] * df["Price"]

print("===== SALES DATA =====")
print(df)

print("\n===== TOTAL SALES =====")
print(df["Total_Sales"].sum())

print("\n===== TOTAL QUANTITY SOLD =====")
print(df["Quantity"].sum())

print("\n===== SALES BY PRODUCT =====")
print(df.groupby("Product")["Total_Sales"].sum())

print("\n===== SALES BY CITY =====")
print(df.groupby("City")["Total_Sales"].sum())
import matplotlib.pyplot as plt

# Sales by product chart
product_sales = df.groupby("Product")["Total_Sales"].sum()

product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()