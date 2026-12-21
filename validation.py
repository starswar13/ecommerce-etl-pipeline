from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from Cleaning import *
from Transformation import * 
def check_missing_values(df):
    print("\n Checking Missing Values: ")
    missing_values = df.select([count(when(col(c).isNull(),1)).alias(c) for c in df.columns])
    missing_values.show()
    total_missing = 0  
    for c in df.columns:
        total_missing += df.filter(col(c).isNull()).count()
    print("Total Missing Values are ",total_missing)
    return total_missing
    
def check_duplicates(df):
    print("\nChecking Duplicates Rows :")
    total_rows = df.count()
    unique_rows = df.dropDuplicates().count()
    duplicates = total_rows - unique_rows
    print("Total Rows :",total_rows)
    print("Duplicate Rows :",duplicates)
    return duplicates

def check_invalid_quantity(df):
    print("Checking Invalid Quantity :")
    invalid_rows = df.filter(df.quantity <= 0 )
    invalid_count = invalid_rows.count()
    print("Invalid Quantity Rows : ",invalid_count)
    return invalid_count

def check_invalid_price(df):
    print("\nChecking Invalid Product Prices:")

    invalid_rows = df.filter(df.price <= 0)
    invalid_count = invalid_rows.count()

    print("Invalid Price Rows:", invalid_count)

    return invalid_count

def check_invalid_status(df):
    print("\nChecking Invalid Order Status:")

    valid_status = ["Delivered", "Pending", "Cancelled"]

    invalid_rows = df.filter(~df.status.isin(valid_status))
    invalid_count = invalid_rows.count()

    print("Invalid Status Rows:", invalid_count)

    return invalid_count

def check_invalid_total_amount(df):
    print("\nChecking Invalid Total Amount:")

    invalid_rows = df.filter(df.total_amount <= 0)
    invalid_count = invalid_rows.count()

    print("Invalid Total Amount Rows:", invalid_count)

    return invalid_count


def get_rejected_records(df):

    # Identify invalid records
    invalid_rows = df.filter(
        (df.quantity <= 0)
        | (df.price <= 0)
        | (~df.status.isin(["Delivered", "Pending", "Cancelled"]))
        | (df.total_amount <= 0)
        | (
            col("product_id").isNull()
            | col("order_id").isNull()
            | col("customer_id").isNull()
            | col("order_date").isNull()
            | col("status").isNull()
            | col("name").isNull()
            | col("city").isNull()
            | col("signup_date").isNull()
            | col("item_id").isNull()
            | col("quantity").isNull()
            | col("product_name").isNull()
            | col("category").isNull()
            | col("price").isNull()
            | col("total_amount").isNull()
        )
    )

    duplicate_rows = df.exceptAll(df.dropDuplicates())

    rejected_rows = invalid_rows.union(duplicate_rows).dropDuplicates()

    return rejected_rows
