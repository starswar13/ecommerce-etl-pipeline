
import pandas as pd
import os

# Create raw data directory
os.makedirs("data/raw", exist_ok=True)

# Customers
customers = pd.DataFrame([
    [1, "Aarav", "Mumbai", "2024-01-10"],
    [2, "Priya", "Pune", "2024-02-15"],
    [3, "Rohan", "Delhi", "2024-03-20"],
    [4, "Sneha", "Bangalore", "2024-04-05"],
    [5, "Karan", "Mumbai", "2024-05-12"],
    [6, "Ananya", "Pune", "2024-06-18"],
    [7, "Rahul", "Delhi", "2024-07-22"],
    [8, "Isha", "Hyderabad", "2024-08-30"],
], columns=["customer_id", "name", "city", "signup_date"])

# Products
products = pd.DataFrame([
    [101, "Laptop", "Electronics", 55000],
    [102, "Mouse", "Electronics", 800],
    [103, "Keyboard", "Electronics", 1500],
    [104, "Headphones", "Electronics", 2500],
    [105, "T-Shirt", "Clothing", 700],
    [106, "Jeans", "Clothing", 1800],
    [107, "Shoes", "Footwear", 3000],
    [108, "Backpack", "Accessories", 1200],
], columns=["product_id", "product_name", "category", "price"])

# Orders
orders = pd.DataFrame([
    [1001, 1, "2024-09-01", "Delivered"],
    [1002, 2, "2024-09-02", "Delivered"],
    [1003, 3, "2024-09-03", "Cancelled"],
    [1004, 4, "2024-09-04", "Delivered"],
    [1005, 5, "2024-09-05", "Pending"],
    [1006, 6, "2024-09-06", "Delivered"],
    [1007, 7, "2024-09-07", "Delivered"],
    [1008, 8, "2024-09-08", "Cancelled"],
    [1009, 1, "2024-09-09", "Delivered"],
    [1010, 2, "2024-09-10", "Pending"],
], columns=["order_id", "customer_id", "order_date", "status"])

# Order items
order_items = pd.DataFrame([
    [1, 1001, 101, 1],
    [2, 1001, 102, 2],
    [3, 1002, 105, 2],
    [4, 1002, 106, 1],
    [5, 1003, 103, 1],
    [6, 1004, 107, 1],
    [7, 1004, 108, 1],
    [8, 1005, 104, 2],
    [9, 1006, 101, 1],
    [10, 1006, 103, 1],
    [11, 1007, 106, 2],
    [12, 1008, 102, 1],
    [13, 1009, 104, 1],
    [14, 1009, 108, 2],
    [15, 1010, 105, 3],
], columns=["item_id", "order_id", "product_id", "quantity"])

# Save CSV files
customers.to_csv("data/raw/customers.csv", index=False)
products.to_csv("data/raw/products.csv", index=False)
orders.to_csv("data/raw/orders.csv", index=False)
order_items.to_csv("data/raw/order_items.csv", index=False)

print("Raw datasets created successfully!")

print("\nCustomers:")
print(customers.head())

print("\nProducts:")
print(products.head())

print("\nOrders:")
print(orders.head())

print("\nOrder Items:")
print(order_items.head())
 