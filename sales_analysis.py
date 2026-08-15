import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("data/ecommerce_sales_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# Display first 5 rows
print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())
print("\nMissing Values:")
print(df.isnull().sum())
# Handle missing values

# Fill missing Discount values with median
df["Discount"] = df["Discount"].fillna(df["Discount"].median())

# Fill missing City values with "Unknown"
df["City"] = df["City"].fillna("Unknown")

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())
# Check for duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())
print("\nDuplicate Rows:")
print(df[df.duplicated()])
# Remove duplicate records
df = df.drop_duplicates()

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())
# Convert Order_Date to datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

print("\nOrder Date Data Type:")
print(df["Order_Date"].dtype)
# Final dataset shape after cleaning
print("\nFinal Dataset Shape:")
print(df.shape)
# Overall Sales and Profit Analysis

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
average_sales = df["Sales"].mean()
average_profit = df["Profit"].mean()
total_quantity = df["Quantity"].sum()

print("\n--- Overall Business Performance ---")
print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Average Sales per Order:", average_sales)
print("Average Profit per Order:", average_profit)
print("Total Quantity Sold:", total_quantity)
# Category-wise Sales and Profit Analysis

category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum().sort_values(
    by="Sales", ascending=False
)

print("\n--- Category-wise Sales and Profit ---")
print(category_analysis)
# Visualize Category-wise Sales

plt.figure(figsize=(10, 6))

plt.bar(category_analysis.index, category_analysis["Sales"])

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("visualizations/sales_by_category.png", bbox_inches="tight")

plt.show()
# Visualize Category-wise Profit

plt.figure(figsize=(10, 6))

plt.bar(category_analysis.index, category_analysis["Profit"])

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("visualizations/profit_by_category.png", bbox_inches="tight")

plt.show()
# Product-wise Sales and Profit Analysis

product_analysis = df.groupby("Product")[["Sales", "Profit"]].sum().sort_values(
    by="Sales", ascending=False
)

print("\n--- Product-wise Sales and Profit ---")
print(product_analysis)
# --- Sales by Region ---

region_sales = df.groupby("Region")["Sales"].sum()

print("\n--- Region-wise Sales ---")
print(region_sales)

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar")

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig("visualizations/sales_by_region.png", bbox_inches="tight")

plt.show()
# Sales by Product
product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

print("\n--- Product-wise Sales ---")
print(product_sales)

plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar")

plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png", bbox_inches="tight")
plt.show()
# Profit by Region
region_profit = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)

print("\n--- Profit by Region ---")
print(region_profit)

plt.figure(figsize=(8, 5))
region_profit.plot(kind="bar")

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/profit_by_region.png", bbox_inches="tight")
plt.show()
# Sales by Payment Mode
payment_sales = df.groupby("Payment_Mode")["Sales"].sum().sort_values(ascending=False)

print("\n--- Sales by Payment Mode ---")
print(payment_sales)

plt.figure(figsize=(8, 5))
payment_sales.plot(kind="bar")

plt.title("Sales by Payment Mode")
plt.xlabel("Payment Mode")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/sales_by_payment_mode.png", bbox_inches="tight")
plt.show()
# Top 10 Products by Sales
top_products = df.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(10)

print("\n--- Top 10 Products by Sales ---")
print(top_products)

plt.figure(figsize=(10, 6))
top_products.plot(kind="bar")

plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/top_10_products_sales.png", bbox_inches="tight")
plt.show()
# Monthly Sales Trend

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = df.groupby(
    df["Order_Date"].dt.to_period("M")
)["Sales"].sum()

print("\n--- Monthly Sales ---")
print(monthly_sales)

plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("visualizations/monthly_sales_trend.png", bbox_inches="tight")
plt.show()
# Monthly Profit Trend
monthly_profit = df.groupby(df['Order_Date'].dt.to_period('M'))['Profit'].sum()

plt.figure(figsize=(12, 6))
plt.plot(monthly_profit.index.astype(str), monthly_profit.values, marker='o')
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig("visualizations/monthly_profit_trend.png", bbox_inches="tight")
plt.show()
# --- Top 5 Products by Profit ---

top_profit_products = (
    df.groupby('Product')['Profit']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\n--- Top 5 Products by Profit ---")
print(top_profit_products)
# Discount vs Profit Analysis
print("\n--- Discount vs Profit ---")
discount_profit = df.groupby('Discount')['Profit'].mean()
print(discount_profit)

plt.figure(figsize=(8,5))
plt.bar(discount_profit.index.astype(str), discount_profit.values)
plt.title("Average Profit by Discount")
plt.xlabel("Discount")
plt.ylabel("Average Profit")
plt.savefig("visualizations/top_5_products_profit.png", bbox_inches="tight")
plt.savefig("visualizations/discount_vs_profit.png", bbox_inches="tight")
plt.show()