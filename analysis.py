# ==========================================
# AMAZON INDIA SALES ANALYSIS MINI PROJECT
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# Q1. Load the Dataset
# ==========================================

df = pd.read_excel("am.xlsx")

print("=" * 60)
print("Q1. FIRST FIVE RECORDS")
print("=" * 60)
print(df.head())

# ==========================================
# Q2. Dataset Overview
# ==========================================

print("\n" + "=" * 60)
print("Q2. DATASET OVERVIEW")
print("=" * 60)

print("Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nStatistical Summary:")
print(df.describe())

# ==========================================
# Q3. KPI Analysis
# ==========================================

print("\n" + "=" * 60)
print("Q3. KPI ANALYSIS")
print("=" * 60)

total_sales = df["TotalAmount"].sum()
total_orders = df["OrderID"].nunique()
average_sales = df["TotalAmount"].mean()
maximum_sales = df["TotalAmount"].max()
minimum_sales = df["TotalAmount"].min()

print("Total Sales :", total_sales)
print("Total Orders :", total_orders)
print("Average Sales :", average_sales)
print("Maximum Sales :", maximum_sales)
print("Minimum Sales :", minimum_sales)

if "Profit" in df.columns:
    print("Total Profit :", df["Profit"].sum())
    print("Average Profit :", df["Profit"].mean())
else:
    print("Profit column not available.")

# ==========================================
# Q4. Sales by State
# ==========================================

print("\n" + "=" * 60)
print("Q4. SALES BY STATE")
print("=" * 60)

state_sales = df.groupby("State")["TotalAmount"].sum().sort_values(ascending=False)
print(state_sales)

# ==========================================
# Q5. Sales by Category
# ==========================================

print("\n" + "=" * 60)
print("Q5. SALES BY CATEGORY")
print("=" * 60)

category_sales = df.groupby("Category")["TotalAmount"].sum()
print(category_sales)

# ==========================================
# Q7. Sales by Sub-Category
# ==========================================

print("\n" + "=" * 60)
print("Q7. SALES BY SUB-CATEGORY")
print("=" * 60)

if "SubCategory" in df.columns:
    subcategory_sales = df.groupby("SubCategory")["TotalAmount"].sum()
    print(subcategory_sales)
else:
    print("SubCategory column not available.")

# ==========================================
# Q9. Top 5 Customers
# ==========================================

print("\n" + "=" * 60)
print("Q9. TOP 5 CUSTOMERS")
print("=" * 60)

top_customers = (
    df.groupby("CustomerName")["TotalAmount"]
      .sum()
      .sort_values(ascending=False)
      .head(5)
)

print(top_customers)

# ==========================================
# Q10. Quantity Sold for Each Product
# ==========================================

print("\n" + "=" * 60)
print("Q10. PRODUCT QUANTITY")
print("=" * 60)

product_quantity = df.groupby("ProductName")["Quantity"].sum()
print(product_quantity)

# ==========================================
# Q11. Payment Analysis
# ==========================================

print("\n" + "=" * 60)
print("Q11. PAYMENT METHOD")
print("=" * 60)

payment = df.groupby("PaymentMethod")["OrderID"].count()
print(payment)

# ==========================================
# Q12. Monthly Sales Trend
# ==========================================

print("\n" + "=" * 60)
print("Q12. MONTHLY SALES")
print("=" * 60)

df["OrderDate"] = pd.to_datetime(df["OrderDate"])

df["Month"] = df["OrderDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["TotalAmount"].sum()

print(monthly_sales)

# ==========================================
# Q13. State-wise Category Sales
# ==========================================

print("\n" + "=" * 60)
print("Q13. STATE & CATEGORY SALES")
print("=" * 60)

state_category = df.groupby(["State", "Category"])["TotalAmount"].sum()

print(state_category)

# ==========================================
# Q15. Bar Chart
# ==========================================

plt.figure(figsize=(10,5))

state_sales.plot(kind="bar")

plt.title("Sales by State")
plt.xlabel("State")
plt.ylabel("Sales")

plt.tight_layout()
plt.show()

# ==========================================
# Q16. Pie Chart
# ==========================================

plt.figure(figsize=(7,7))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Category-wise Sales")
plt.ylabel("")

plt.tight_layout()
plt.show()

# ==========================================
# Q17. Monthly Sales Trend
# ==========================================

plt.figure(figsize=(10,5))

monthly_sales.plot(
    kind="line",
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.grid(True)

plt.tight_layout()
plt.show()

# ==========================================
# Q18. Top 10 Products
# ==========================================

top_products = (
    df.groupby("ProductName")["TotalAmount"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(10,6))

top_products.plot(kind="barh")

plt.title("Top 10 Products by Sales")
plt.xlabel("Sales")
plt.ylabel("Product")

plt.tight_layout()
plt.show()

print("\n")
print("=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY")
print("=" * 60)