# Linux-Based Automated ETL Pipeline for E-Commerce Analytics

## 📌 Project Overview

This project implements an automated ETL pipeline for e-commerce
analytics using Linux, Python, PostgreSQL, SQL and Bash.

The pipeline extracts order data from a CSV file, performs data
quality validation, transforms the data, loads it into PostgreSQL,
and generates analytical reports.

## 🛠 Technologies Used

- Linux / Ubuntu
- WSL
- Python
- Pandas
- SQLAlchemy
- PostgreSQL
- SQL
- Bash
- Cron
- Git

## 🔄 ETL Architecture

CSV Data
   ↓
Data Quality Check
   ↓
Extract
   ↓
Transform
   ↓
Load
   ↓
PostgreSQL
   ↓
SQL Analytics
   ↓
Logs

## 📂 Project Structure

ecommerce-et1/
│
├── data/
│   └── orders.csv
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   ├── data_quality.py
│   └── run_pipeline.sh
│
├── sql/
│   └── analytics.sql
│
├── logs/
│   └── pipeline.log
│
├── config/
│
├── .gitignore
├── README.md
└── venv/

## 📊 Analytics

The pipeline calculates:

- Total revenue
- Total orders
- Total items sold
- Average order value
- Revenue by product

## 📈 Current Results

Total Revenue: 8100

Completed Orders: 7

Items Sold: 13

Average Order Value: 1157.14

Top Product: P004

## ⚙️ Automation

Linux Cron is configured to execute the ETL pipeline automatically
every day at 9:00 AM.

## ▶️ Run the Pipeline

Activate the Python environment:

source venv/bin/activate

Run:

./scripts/run_pipeline.sh

## 👨‍💻 Author

Syed Huzaifa
