from pyspark.sql import SparkSession
from pyspark.sql.functions import*
from Cleaning import *
from Transformation import *
from validation import *
from Write import write_data
spark = SparkSession.builder.appName("Test Transformations").getOrCreate()

# Clean the data
Customers, Orders_Items, Orders, Products = clean_data(spark)

# Transform the data
df = transform_data(spark,Customers, Orders_Items, Orders, Products)

# Display the final dataset
df.show()
df.printSchema()
check_missing_values(df)
check_duplicates(df)
check_invalid_quantity(df)
check_invalid_price(df)
check_invalid_status(df)
check_invalid_total_amount(df)
write_data(df)
spark.stop()