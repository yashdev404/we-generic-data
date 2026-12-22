
import os
import pandas as pd

from sqlalchemy import create_engine, text
from pathlib import Path
from urllib.parse import quote_plus
from dotenv import load_dotenv

load_dotenv()

# Locate the project and cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
cleaned_file = project_folder / "data" / "processed" / "products_cleaned.csv"

# PostgreSQL connection
database_password = os.getenv("DB_PASSWORD")

if not database_password:
    raise ValueError("DB_PASSWORD is missing from the .env file.")

database_url = (
    f"postgresql+psycopg2://postgres:{quote_plus(database_password)}"
    "@localhost:5433/we_generic_data"
)


def load_products_into_database():
    print("Connecting to PostgreSQL...")

    database_engine = create_engine(database_url)

    try:
        print("Reading cleaned dataset...")
        products = pd.read_csv(cleaned_file)

        if products.empty:
            raise ValueError("The cleaned dataset is empty.")

        print(f"Preparing to load {len(products)} products...")

        # Replace existing records safely within one transaction
        with database_engine.begin() as database_connection:

            database_connection.execute(
                text("TRUNCATE TABLE products")
            )

            products.to_sql(
                name="products",
                con=database_connection,
                if_exists="append",
                index=False,
                method="multi",
                chunksize=500
            )

        print("Product data loaded successfully!")
        print(f"Total records loaded: {len(products)}")

    finally:
        database_engine.dispose()


if __name__ == "__main__":
    load_products_into_database()
