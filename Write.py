def write_data(df):
    output_path = "data/processed/ecommerce_data"

    df.write \
        .mode("overwrite") \
        .format("parquet") \
        .save(output_path)

    print("Data successfully saved!")



def write_rejected_data(df):

    output_path = "data/Reject/invalid_records"

    df.write \
        .mode("overwrite") \
        .format("parquet") \
        .save(output_path)

    print("Rejected records successfully saved!")
