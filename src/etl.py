
import pandas as pd
from pathlib import Path

# Project paths
ROOT = Path(__file__).resolve().parent.parent
RAW_FILE = ROOT / "data" / "raw" / "walmart_revised.tsv"
OUTPUT_FILE = ROOT / "data" / "processed" / "products_cleaned.csv"


def load_data():
    """Load the raw TSV dataset."""
    return pd.read_csv(RAW_FILE, sep="\t")


def clean_data(df):
    """Clean and standardize product data."""

    # Standardize column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove exact duplicate rows
    df = df.drop_duplicates().copy()

    # Clean text columns
    text_columns = [
        "product_id",
        "product_category",
        "product_brand",
        "product_name",
        "product_description",
        "product_currency",
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()
        df[column] = df[column].replace("", pd.NA)

    # Handle missing categorical values
    df["product_category"] = df["product_category"].fillna("Unknown")
    df["product_brand"] = df["product_brand"].fillna("Unknown")

    # Convert numeric columns
    df["product_price"] = pd.to_numeric(
        df["product_price"], errors="coerce"
    )

    df["product_rating"] = pd.to_numeric(
        df["product_rating"], errors="coerce"
    )

    df["product_reviews_count"] = pd.to_numeric(
        df["product_reviews_count"], errors="coerce"
    )

    # Normalize timestamps to UTC
    df["crawl_timestamp"] = pd.to_datetime(
        df["crawl_timestamp"],
        format="mixed",
        utc=True,
        errors="coerce"
    )

    # Data quality flags
    df["is_valid_price"] = (
        df["product_price"].notna()
        & (df["product_price"] > 0)
    )
    df["is_valid_rating"] = (
        df["product_rating"].notna()
        & df["product_rating"].between(1, 5)
)

# Check whether review counts are present and non-negative
    df["is_valid_reviews_count"] = (
        df["product_reviews_count"].notna()
        & (df["product_reviews_count"] >= 0)
)

    return df


def main():
    print("Loading raw dataset...")
    df = load_data()

    print(f"Raw records: {len(df)}")

    print("Cleaning dataset...")
    cleaned_df = clean_data(df)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(OUTPUT_FILE, index=False)

    print("\n--- ETL SUMMARY ---")
    print(f"Cleaned records: {len(cleaned_df)}")
    print(f"Columns: {len(cleaned_df.columns)}")
    print(f"Output: {OUTPUT_FILE}")
    print("\nMissing values after cleaning:")
    print(cleaned_df.isna().sum())

    print("\nData quality checks:")
    print("Valid prices:", cleaned_df["is_valid_price"].sum())
    print("Valid ratings:", cleaned_df["is_valid_rating"].sum())
    print(
        "Valid review counts:",
        cleaned_df["is_valid_reviews_count"].sum()
    )


if __name__ == "__main__":
    main()
