
import pandas as pd

# CSV file load karna
df = pd.read_csv("ecommerce_sample_1000_records.csv")

print("====================================")
print(" Amazon DATA ANALYTICS PROJECT")
print("====================================")

# 1. Total records
print("\nTotal Records:", len(df))

# 2. Total orders
print("Total Orders:", df["Order_ID"].nunique())

# 3. Total sales
total_sales = df["Net_Sales_INR"].sum()
print("Total Sales: Rs.", round(total_sales, 2))

# 4. Total profit
total_profit = df["Profit_INR"].sum()
print("Total Profit: Rs.", round(total_profit, 2))

# 5. Total quantity sold
total_quantity = df["Quantity"].sum()
print("Total Quantity:", total_quantity)

# 6. Top 5 products by quantity
top_products = (
    df.groupby("Product_Name")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop 5 Products by Quantity Sold:")
print(top_products)

# 7. Order status analysis
print("\nOrder Status Analysis:")
print(df["Order_Status"].value_counts())

# 8. Category-wise sales
category_sales = (
    df.groupby("Category")["Net_Sales_INR"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCategory-wise Sales:")
print(category_sales)



import matplotlib.pyplot as plt

# Category-wise sales bar chart
category_sales = df.groupby("Category")["Net_Sales_INR"].sum()
category_sales = category_sales.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
category_sales.plot(kind="bar")

plt.title("Amazon Sales by Category")
plt.xlabel("Product Category")
plt.ylabel("Net Sales (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("category_sales.png")
plt.show()



# Step 10: Monthly Sales and Profit Analysis

import matplotlib.pyplot as plt

# Order_Date ko date format mein convert karna
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Month ke hisaab se sales aur profit calculate karna
df["Month"] = df["Order_Date"].dt.to_period("M")

monthly_data = df.groupby("Month")[
    ["Net_Sales_INR", "Profit_INR"]
].sum()

print("\nMonthly Sales and Profit:")
print(monthly_data.round(2))

# Monthly Sales Graph
monthly_data["Net_Sales_INR"].plot(
    kind="line",
    marker="o",
    figsize=(10, 5)
)

plt.title("Monthly Amazon Sales")
plt.xlabel("Month")
plt.ylabel("Net Sales (INR)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("monthly_sales.png")
plt.show()

# Monthly Profit Graph
monthly_data["Profit_INR"].plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Monthly Amazon Profit")
plt.xlabel("Month")
plt.ylabel("Profit (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_profit.png")
plt.show()
