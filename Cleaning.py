from ingestion import load_data


def Check_Missing_Values(df, name):

    print(f"\nChecking Missing Values: {name}")

    for column in df.columns:
        missing = df.filter(df[column].isNull()).count()
        print(f"{column}: {missing}")


def Check_Duplicates(df, name):

    print(f"\nChecking Duplicates: {name}")

    total_rows = df.count()
    unique_rows = df.dropDuplicates().count()

    duplicates = total_rows - unique_rows

    print("Total Rows:", total_rows)
    print("Duplicate Rows:", duplicates)


def Check_Date_Types(df, name):

    print(f"\nChecking Data Types: {name}")
    df.printSchema()


def clean_data(spark):

    Customers, Orders_items, Orders, Products = load_data(spark)

    Check_Missing_Values(Customers, "Customers")
    Check_Missing_Values(Orders_items, "Order Items")
    Check_Missing_Values(Orders, "Orders")
    Check_Missing_Values(Products, "Products")

    Check_Duplicates(Customers, "Customers")
    Check_Duplicates(Orders_items, "Order Items")
    Check_Duplicates(Orders, "Orders")
    Check_Duplicates(Products, "Products")

    from pyspark.sql.functions import to_date

    Customers = Customers.withColumn(
        "signup_date",
        to_date("signup_date")
    )

    Orders = Orders.withColumn(
        "order_date",
        to_date("order_date")
    )

    Check_Date_Types(Customers, "Customers")
    Check_Date_Types(Orders_items, "Order Items")
    Check_Date_Types(Orders, "Orders")
    Check_Date_Types(Products, "Products")

    return Customers, Orders_items, Orders, Products