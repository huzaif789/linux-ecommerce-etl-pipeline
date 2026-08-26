import pandas as pd


def transform_orders(df):

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Convert order_date to date format
    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    # Calculate revenue
    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    # Keep only completed orders
    df = df[
        df["status"] == "Completed"
    ]

    return df


if __name__ == "__main__":

    # Read CSV
    df = pd.read_csv(
        "data/orders.csv"
    )

    # Transform data
    result = transform_orders(df)

    print("Data transformed successfully!")

    print(result)
