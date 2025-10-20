# ETL with Polars and DuckDB

This project implements a local ETL pipeline using Polars for data transformation and DuckDB as an embedded analytical database.
The goal is to practice building modular and reproducible data pipelines for analytical workloads.

Dataset available on [Mavenanalytics](https://mavenanalytics.io/data-playground/jordan-lebron-career-stats)

## 📌 Objectives

* Practice Extract, Transform, Load (ETL) processes using modern Python tools.
* Clean, normalize, and combine datasets with Polars.
* Store processed data in DuckDB for analytical SQL queries.
* Maintain a modular structure that resembles a production-like environment.

## ⚙️ Technologies Used

* [Polars](https://www.pola.rs/)
* [DuckDB](https://duckdb.org/) 
* [Python 3.10+](https://www.python.org/).

## 📂 Project Structure
```
etl-polars-duckdb/
│── data/                 # Datasets crudos y procesados
│   │── processed         # Processed data sets in parquet
│   │── raw               # Raw datasets in CSV
│   │── staging           # Loaded data in parquets for transformation
│   │── nba.duckdb        # DuckDB database with the tables available 
│── notebooks/            # For future exploracion and validation
│── src/                  # Scripts of the pipeline
│   │── extract.py        # Data extraction 
│   │── transform.py      # Clean and normalize with polars 
│   │── load.py           # Load data to Duckdb
│   │── query_duckdb.py   # Queries fetch data from Duckdb
│── tests/                # Simple unit tests 
│── README.md             # documentation 

```

