from pyspark.sql.functions import col

def transform_data(Customers, Orders_Items, Orders, Products):

    df = Orders.join(Customers,on="customer_id",how="inner")
    df = df.join(Orders_Items,on="order_id",how="inner")
    df = df.join(Products,on="product_id",how="inner")
    df = df.withColumn("total_amount",col("quantity") * col("price"))
    return df
    