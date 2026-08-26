import pandas as pd

FILE = "data/orders.csv"

print("=================================")
print("DATA QUALITY CHECK")
print("=================================")

df = pd.read_csv(FILE)

errors = []

# Check duplicate order IDs
if df["order_id"].duplicated().any():
    errors.append("Duplicate order_id found")

# Check missing values
if df.isnull().sum().sum() > 0:
    errors.append("Missing values found")

# Check quantity
if (df["quantity"] <= 0).any():
    errors.append("Invalid quantity found")

# Check unit price
if (df["unit_price"] <= 0).any():
    errors.append("Invalid unit price found")

# Check status
valid_status = ["Completed", "Cancelled"]

if not df["status"].isin(valid_status).all():
    errors.append("Invalid order status found")

if errors:
    print("DATA QUALITY CHECK FAILED")

    for error in errors:
        print("ERROR:", error)

    exit(1)

print("DATA QUALITY CHECK PASSED")
print("Rows checked:", len(df))
print("=================================")
