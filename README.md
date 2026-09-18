# Linux-Based Automated ETL Pipeline for E-Commerce Analytics

## 📌 Project Overview

This project implements an automated ETL pipeline for e-commerce analytics using Linux, Python, PostgreSQL, SQL, Bash, and Cron.

The pipeline processes order data from a CSV file, performs data-quality validation and transformation, loads completed orders into PostgreSQL, runs SQL analytics, and stores execution output in log files.

## 🛠 Technologies Used

* Linux / Ubuntu
* Windows Subsystem for Linux (WSL)
* Python
* Pandas
* SQLAlchemy
* PostgreSQL
* SQL
* Bash
* Cron
* Git / GitHub

## 🔄 ETL Architecture

```text
CSV Order Data
      ↓
Data Quality Check
      ↓
Data Transformation
      ↓
PostgreSQL
      ↓
SQL Analytics
      ↓
Execution Logs
```

## 📂 Project Structure

```text
linux-ecommerce-etl-pipeline/
│
├── data/
│   └── orders.csv
│
├── scripts/
│   ├── data_quality.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── run_pipeline.sh
│
├── sql/
├── README.md
└── .gitignore
```

## ⚙️ Pipeline Workflow

### 1. Data Quality Check

The pipeline validates the source order data before processing.

Current dataset:

```text
Rows checked: 8
Data Quality Check: PASSED
```

### 2. Data Transformation

Python and Pandas are used to clean and transform the order data.

The transformation includes:

* Removing duplicate records
* Converting order dates
* Calculating revenue
* Filtering completed orders

Revenue is calculated as:

```text
revenue = quantity × unit_price
```

After transformation, 7 completed orders are available for analytics.

### 3. PostgreSQL Load

The transformed data is loaded into PostgreSQL using SQLAlchemy.

Database:

```text
ecommerce
```

Table:

```text
orders
```

### 4. SQL Analytics

The pipeline automatically executes analytical SQL queries after loading the data.

Current results:

| Metric              |  Result |
| ------------------- | ------: |
| Total Revenue       |    8100 |
| Total Orders        |       7 |
| Total Items Sold    |      13 |
| Average Order Value | 1157.14 |

### 📊 Product Performance

| Product | Items Sold | Revenue |
| ------- | ---------: | ------: |
| P004    |          4 |    3200 |
| P002    |          2 |    2400 |
| P001    |          3 |    1500 |
| P003    |          4 |    1000 |

## ▶️ Run the Pipeline

Create and activate the Python virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install the required Python packages:

```bash
pip install pandas sqlalchemy psycopg2-binary
```

Make the pipeline executable:

```bash
chmod +x scripts/run_pipeline.sh
```

Run the complete pipeline:

```bash
./scripts/run_pipeline.sh
```

A successful execution ends with:

```text
=================================
E-COMMERCE ETL PIPELINE FINISHED
=================================
```

## ⏰ Cron Automation

The ETL pipeline is automated using Linux Cron.

The configured schedule runs the pipeline every day at:

```text
09:00 AM IST
```

Cron configuration:

```cron
0 9 * * * cd /home/huzaiff/linux-ecommerce-etl-pipeline && PATH=/home/huzaiff/linux-ecommerce-etl-pipeline/venv/bin:/usr/bin:/bin ./scripts/run_pipeline.sh >> logs/cron.log 2>&1
```

The automation was tested by temporarily scheduling the pipeline to execute every minute and verifying execution through the Cron service logs.

## 📝 Pipeline Logs

Cron execution output is stored in:

```text
logs/cron.log
```

View the latest log with:

```bash
tail -n 40 logs/cron.log
```

## 💡 Key Features

* Automated ETL workflow
* Data-quality validation
* Pandas-based data transformation
* PostgreSQL database integration
* SQL-based business analytics
* Automated revenue calculation
* Bash pipeline orchestration
* Cron-based scheduling
* Persistent execution logging
* Linux/WSL environment

## 🎯 Project Outcome

The project demonstrates how Linux automation, Python data processing, PostgreSQL, SQL analytics, Bash scripting, and Cron scheduling can be combined to build an end-to-end automated data pipeline.

The current pipeline successfully processes 8 source records, loads 7 completed orders, and produces automated e-commerce analytics.

## 👤 Author

Syed Huzaifa

GitHub: huzaif789

