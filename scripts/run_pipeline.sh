#!/bin/bash

echo "================================="
echo "E-COMMERCE ETL PIPELINE STARTED"
echo "================================="

echo "Running Data Quality Check..."
python3 scripts/data_quality.py

if [ $? -ne 0 ]; then
    echo "Data quality check failed!"
    exit 1
fi

echo "Data quality check completed!"

echo "Running Transform..."
python3 scripts/transform.py

if [ $? -ne 0 ]; then
    echo "Transform failed!"
    exit 1
fi

echo "Transform completed!"

echo "Running Load..."
python3 scripts/load.py

if [ $? -ne 0 ]; then
    echo "Load failed!"
    exit 1
fi

echo "Load completed!"

echo "Running Analytics..."

psql -U postgres -h 127.0.0.1 -d ecommerce -f sql/analytics.sql

echo "================================="
echo "E-COMMERCE ETL PIPELINE FINISHED"
echo "================================="
