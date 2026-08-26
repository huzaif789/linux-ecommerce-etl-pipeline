import pandas as pd


def extract_orders():

    file_path = "data/orders.csv"

    df = pd.read_csv(file_path)

    print("Data extracted successfully!")

    print(df)

    return df


if __name__ == "__main__":
    extract_orders()
