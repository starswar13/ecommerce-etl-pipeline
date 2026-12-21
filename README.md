# E-commerce ETL Pipeline using PySpark

## Project Overview

This project implements a local E-commerce ETL (Extract, Transform, Load) pipeline using Apache PySpark.

The pipeline ingests raw E-commerce CSV datasets, performs data checks and transformations, validates data quality, and stores successfully validated data in Parquet format.

The project demonstrates core Data Engineering concepts, including data ingestion, Spark DataFrame transformations, data quality validation, logging, error handling, and data storage.

## Technologies Used

- Python
- Apache PySpark
- Apache Parquet
- CSV
- Git and GitHub

## Project Architecture

```text
Raw CSV Files
     |
     v
Data Ingestion
     |
     v
Data Cleaning
     |
     v
Data Transformation
     |
     v
Data Validation
     |
     v
 Validation Result
    /       \
  Pass      Fail
   |          |
   v          v
Processed   Pipeline
 Parquet     Stops
```

## Datasets

The pipeline processes four datasets:

1. Customers
2. Orders
3. Order Items
4. Products

## Project Features

### 1. Data Ingestion
- Reads multiple CSV datasets using PySpark.
- Loads customer, order, order item, and product data.

### 2. Data Cleaning
- Checks for missing values.
- Identifies duplicate records.
- Converts date columns into appropriate date types.

### 3. Data Transformation
- Joins multiple datasets using common keys.
- Calculates total order item amount using quantity and product price.

### 4. Data Validation
- Checks for missing values.
- Detects duplicate records.
- Validates product prices and order quantities.
- Validates order statuses.
- Checks calculated total amounts.

### 5. Data Storage
- Saves successfully validated data in Parquet format.
- Includes a separate function for writing rejected records.

### 6. Logging and Error Handling
- Records pipeline execution details.
- Logs pipeline progress and errors.
- Stops execution when data validation fails.
- Ensures the Spark session is stopped after execution.

### 7. Data Quality Report

Generates a summary containing:
- Total records processed.
- Missing values.
- Duplicate records.
- Invalid quantities.
- Invalid prices.
- Invalid order statuses.

## Project Structure

```text
Ecommerce-ETL-Pipeline/
│
├── data/
│   └── raw/
│       ├── customers.csv
│       ├── orders.csv
│       ├── order_items.csv
│       └── products.csv
│
├── ingestion.py
├── Cleaning.py
├── Transformation.py
├── validation.py
├── Write.py
├── pipeline.py
│
├── Testing Ingestion.py
├── Testing Clean Data.py
├── Testing Transformation.py
├── Testing Write.py
├── Raw Data.py
│
├── .gitignore
└── README.md
```

Generated Parquet output and pipeline logs are created during execution and are excluded from Git tracking.

## How to Run the Project

### Prerequisites

- Python
- Java
- Apache PySpark

### Installation

Install PySpark:

```bash
pip install pyspark
```

### Execute the Pipeline

Run the following command from the project directory:

```bash
python pipeline.py
```

## Output

After successful execution, the processed dataset is saved in:

```text
data/processed/ecommerce_data/
```

The output is stored in Parquet format.

Pipeline execution logs are recorded in:

```text
pipeline.log
```

## Learning Outcomes

Through this project, I practiced:

- Building ETL pipelines using PySpark.
- Working with Spark DataFrames.
- Performing joins and transformations.
- Implementing data quality validation.
- Handling pipeline failures.
- Working with Parquet storage.
- Implementing Python logging.

## Author

Data Engineering Portfolio Project