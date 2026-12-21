def load_data(spark):

    Customers = spark.read.csv("data/raw/customers.csv",header=True,inferSchema=True)

    Orders_Items = spark.read.csv("data/raw/order_items.csv",header=True,inferSchema=True)

    Orders = spark.read.csv("data/raw/orders.csv",header=True,inferSchema=True)

    Products = spark.read.csv("data/raw/products.csv",header=True,inferSchema=True)

    return Customers, Orders_Items, Orders, Products