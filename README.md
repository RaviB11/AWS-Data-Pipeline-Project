# Cloud-Ready ETL Pipeline for Business Analytics

This project demonstrates an end-to-end data pipeline solution, showcasing local development with Python and a scalable architecture design for deployment on AWS. This solution is designed to gather and organize raw data, enhance its quality and reliability, and make it available for data-driven growth initiatives.

## 1. Local Implementation: Python ETL Script

A robust ETL (Extract, Transform, Load) pipeline was built using Python and the Pandas library to process raw e-commerce event data.

-   **Extract:** Loads raw event data from a CSV source file.
-   **Transform:**
    -   Performs data cleaning by removing null values and ensuring correct data types.
    -   Enriches the data by creating new features, such as `day_of_week` and `hour_of_day`, to enhance data quality.
    -   Filters the dataset to include only relevant business events.
-   **Load:** Saves the clean, analysis-ready data into a high-performance Parquet file, a standard format for data lakes.

*To run the pipeline locally, execute `python etl_pipeline.py`.*

## 2. Scalable Cloud Architecture on AWS

To handle large volumes of data and automate the process, a scalable cloud-native architecture was designed for this pipeline on Amazon Web Services (AWS).

![AWS Architecture Diagram](./aws_architecture.png)

The workflow is as follows:

1.  **Data Ingestion (S3):** Raw data files from various sources (RDBMS, files, APIs) are landed in an **Amazon S3** bucket, which serves as our data lake's raw zone.
2.  **ETL Processing (AWS Glue & Spark):** The arrival of new data in S3 automatically triggers an **AWS Glue** job. Glue uses a **Spark** engine to run the Python transformation script in a serverless, scalable manner.
3.  **Data Warehousing (Redshift):** The processed, clean data from the Glue job is loaded into an **Amazon Redshift** data warehouse, optimized for fast analytical querying.
4.  **Analysis & Reporting (Athena):** Business analysts and data scientists can then query the data in Redshift directly or use **Amazon Athena** to run ad-hoc queries on the processed data stored in S3.

## Technologies Profiled

-   **Languages:** Python, SQL
-   **Big Data & Cloud:** AWS (S3, Glue, Redshift, Athena), Apache Spark (via Glue)
-   **Libraries:** Pandas
