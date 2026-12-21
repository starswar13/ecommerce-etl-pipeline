import logging
from pyspark.sql import SparkSession
from Cleaning import *
from Transformation import *
from validation import *
from Write import *

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("pipeline.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


def main():

    logger.info("Ecommerce ETL Pipeline Started")

    spark = SparkSession.builder.appName("Ecommerce ETL Pipeline").getOrCreate()

    try:
        logger.info("Loading and cleaning data")

        Customers, Orders_Items, Orders, Products = clean_data(spark)

        logger.info("Data cleaning completed")

        logger.info("Starting data transformation")

        df = transform_data(Customers, Orders_Items, Orders, Products)

        logger.info("Data transformation completed")

        logger.info("Starting data validation")

        missing_values = check_missing_values(df)
        duplicates = check_duplicates(df)
        invalid_quantity = check_invalid_quantity(df)
        invalid_price = check_invalid_price(df)
        invalid_status = check_invalid_status(df)
        invalid_total_amount = check_invalid_total_amount(df)

        total_records = df.count()

        logger.info("========== DATA QUALITY REPORT ==========")
        logger.info(f"Total Records: {total_records}")
        logger.info(f"Missing Values: {missing_values}")
        logger.info(f"Duplicate Records: {duplicates}")
        logger.info(f"Invalid Quantities: {invalid_quantity}")
        logger.info(f"Invalid Prices: {invalid_price}")
        logger.info(f"Invalid Statuses: {invalid_status}")
        logger.info(f"Invalid Total Amounts: {invalid_total_amount}")
        logger.info("=========================================")

        if (
            missing_values > 0
            or duplicates > 0
            or invalid_quantity > 0
            or invalid_price > 0
            or invalid_status > 0
            or invalid_total_amount > 0
        ):
            logger.error("Data validation failed! Pipeline stopped.")
            raise ValueError("Data validation failed! Pipeline stopped.")

        logger.info("All data quality checks passed")

        logger.info("Writing processed data")

        write_data(df)

        logger.info("ETL Pipeline Completed Successfully")

    except Exception:
        logger.exception("ETL Pipeline Failed")
        raise

    finally:
        spark.stop()
        logger.info("Spark Session Stopped")


if __name__ == "__main__":
    main()
