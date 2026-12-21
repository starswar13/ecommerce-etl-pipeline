from pyspark.sql import SparkSession
from Cleaning import clean_data

spark = SparkSession.builder.appName("Test Cleaning").getOrCreate()

Customers, Orders_items, Orders, Products = clean_data(spark)

print("\nCleaning completed successfully!")

print("Customers:", len(Customers))
print("Order Items:", len(Orders_items))
print("Orders:", len(Orders))
print("Products:", len(Products))

spark.stop()