from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Test Parquet Data").getOrCreate()

df = spark.read.parquet("data/processed/ecommerce_data")

df.show()
df.printSchema()

spark.stop()