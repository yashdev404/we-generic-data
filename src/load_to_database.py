
import pandas as pd
from sqlalchemy import create_engine
from pathlib import Path
from urllib.parse import quote_plus

# Locate the project and cleaned dataset
project_folder = Path(__file__).resolve().parent.parent
cleaned_file = project_folder / "data" / "processed" / "products_cleaned.csv"

# PostgreSQL connection
database_password = quote_plus("1234")

database_url = (
    f"postgresql+psycopg2://postgres:{database_password}"
    "@localhost:5433/we_generic_data"
)


def load_products_into_database():
    print("Connecting to PostgreSQL...")

    database_engine = create_engine(database_url)

    print("Reading cleaned dataset...")
    products = pd.read_csv(cleaned_file)

    print(f"Loading {len(products)} products...")

    products.to_sql(
        name="products",
        con=database_engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=500
    )

    print("Product data loaded successfully!")

    database_engine.dispose()


if __name__ == "__main__":
    load_products_into_database()
