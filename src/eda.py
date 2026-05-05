import pandas as pd
from config import DATA_PATH
from logger import get_logger

logger = get_logger()

def load_data():
    logger.info("Loading dataset...")
    df = pd.read_csv(DATA_PATH)
    logger.info(f"Data loaded with shape {df.shape}")
    return df

def run_eda():
    df = load_data()

    print("\nBasic Info:")
    print(df.info())

    print("\nSummary Statistics:")
    print(df.describe())

    print("\nRevenue by City:")
    print(df.groupby("city")["amount"].sum())

    print("\nTop Customers:")
    print(df.groupby("customer_id")["amount"].sum().sort_values(ascending=False))

if __name__ == "__main__":
    run_eda()
