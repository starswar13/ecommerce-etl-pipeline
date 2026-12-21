
from pyspark.sql import SparkSession
from ingestion import load_data

spark = SparkSession.builder.appName("Test Ingestion").getOrCreate()

Customers, Orders_Items, Orders, Products = load_data(spark)

Customers.show()
Orders_Items.show()
Orders.show()
Products.show()

spark.stop()
