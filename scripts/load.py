import pandas as pd
from sqlalchemy import create_engine


def load_data(df):

    # PostgreSQL connection
    engine = create_engine(
        "postgresql://postgres:postgres@localhost:5432/ecommerce"
    )

    # Load data into PostgreSQL
    df.to_sql(
        "orders",
        engine,
        if_exists="replace",
        index=False
    )

    print("Data loaded successfully!")


if __name__ == "__main__":

    # Read transformed data
    df = pd.read_csv("data/orders.csv")

    # Transform
    df = df.drop_duplicates()

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    )

    df["revenue"] = (
        df["quantity"] * df["unit_price"]
    )

    df = df[
        df["status"] == "Completed"
    ]

    # Load
    load_data(df)
