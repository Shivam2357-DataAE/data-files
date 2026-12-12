# Online Retail Data Engineering Project

## project Overview

An end-to-end Data Engineering Project project using the UCI Online Retail  Dataset.

## Technologies Used

\-Python \-PySpark \-Apache Spark \-Delta Lake \-Parquet \-Google Colab \-Google Drive \-Power BI

## Project Architecture

1.Data Ingestion 2.Bronze Layer 3.Silver Layer 4.Gold Layer 5.Parquet Storage 6.Delta Lake Integration 7.Data Quality Vaildation 8.master Pipeline 9.Power BI Dashboard

## key Features

\-Modular ETL pipeline \-Data cleaning and standardization \-Invalid record quarantine \-Duplicate record handling \-Data quality checks \-logging and error handling \-Parquet and Delta Lake storage \-Schema comparsion \-Row-level reconciliation \-Delta transaction history \-Automated pipeline execution \-Power BI dashboard for data

## Project Modules

\-ingestion.py \-bronze.py \-silver.py \-gold.py \-pipeline\_logger.py

## Validation

Bronze, Silver and Gold layesr were validated using schema comparsion, row-level reconciliation and automated data quality checks.end=

## Dashboard

Power BI dashboard for retail sales and business analysis.end=

## Author

Data Engineering Portfolio Project

## Data Engineering Architecture

```mermaid
flowchart TD
    A[Online Retail Data] --> B(Data Ingestion)
    B --> C[Bronze Layer]
    C --> D[Silver Layer]
    D --> E[Gold Layer]
    E --> F[Power BI Dashboard]
   
    C --> G[Parquet Storage]
    C --> H[Delta Lake Integration]

    D --> I[Parquet Storage]
    D --> J[Delta Lake Integration]

    E --> K[Parquet Storage]
    E --> L[Delta Lake Integration]

    M[Master Pipeline] --> B
    M[Master Pipeline] --> C
    M[Master Pipeline] --> D
    M[Master Pipeline] --> E

    N[Data Quality Checks] --> M
    O[logger] --> M
```

&nbsp;

              ## Power BI Dashboard Screenshots

              ### Retail Sales Dashboard

              ![Retail Sales Dashboard](<Screenshot 2026-12-11 093509.png>)

              ### Power BI Report

              [Download Power BI Dashboard](<shivam.pbix>)
              

## Power BI Dashboard Screenshots

### Page 1: Retail Sales Dashboard


![Retail Sales Dashboard](https://github.com/Shivam2357-DataAE/online-retail-data-engineering/blob/main/Screenshot%202026-12-11%20093509.png)



### Power BI Report


[Download Power BI Dashboard]
(shivam.pbix)



## Power BI Dashboard Screenshots

### Page 1: Retail Sales Dashboard


![Retail Sales Dashboard]
(https://github.com/Shivam2357-DataAE/online-retail-data-engineering/blob/main/Screenshot%202026-12-11%20093509.png)



### Power BI Report


[Download Power BI Dashboard]
(shivam.pbix)

