
import pandas as pd

from src.etl import clean_data


def create_sample_data():
    """Create sample product records for ETL testing."""
    return pd.DataFrame([
        {
            "Product ID": "P001",
            "Product Category": "Beauty > Makeup",
            "Product Brand": "Brand A",
            "Product Name": "Lipstick",
            "Product Price": "12.50",
            "Product Description": "Red lipstick",
            "Product Currency": "USD",
            "Product Rating": "4.5",
            "Product Reviews Count": "120",
            "Crawl Timestamp": "2026-12-22T10:00:00+05:30",
        },
        {
            "Product ID": "P001",
            "Product Category": "Beauty > Makeup",
            "Product Brand": "Brand A",
            "Product Name": "Lipstick",
            "Product Price": "12.50",
            "Product Description": "Red lipstick",
            "Product Currency": "USD",
            "Product Rating": "4.5",
            "Product Reviews Count": "120",
            "Crawl Timestamp": "2026-12-22T10:00:00+05:30",
        },
        {
            "Product ID": "P002",
            "Product Category": "",
            "Product Brand": "",
            "Product Name": "Unknown Product",
            "Product Price": "invalid",
            "Product Description": "",
            "Product Currency": "USD",
            "Product Rating": "0",
            "Product Reviews Count": "invalid",
            "Crawl Timestamp": "invalid-date",
        },
        {
            "Product ID": "P003",
            "Product Category": "Health",
            "Product Brand": "Brand B",
            "Product Name": "Supplement",
            "Product Price": "-5",
            "Product Description": "Sample",
            "Product Currency": "USD",
            "Product Rating": "6",
            "Product Reviews Count": "-1",
            "Crawl Timestamp": "2026-12-22T12:00:00Z",
        },
    ])


def test_duplicate_rows_are_removed():
    cleaned_data = clean_data(create_sample_data())

    assert len(cleaned_data) == 3


def test_column_names_are_standardized():
    cleaned_data = clean_data(create_sample_data())

    assert "product_name" in cleaned_data.columns
    assert "product_price" in cleaned_data.columns
    assert "Product Name" not in cleaned_data.columns


def test_missing_categories_and_brands_are_filled():
    cleaned_data = clean_data(create_sample_data())

    missing_category_product = cleaned_data[
        cleaned_data["product_id"] == "P002"
    ].iloc[0]

    assert missing_category_product["product_category"] == "Unknown"
    assert missing_category_product["product_brand"] == "Unknown"


def test_numeric_columns_are_converted():
    cleaned_data = clean_data(create_sample_data())

    assert pd.api.types.is_numeric_dtype(cleaned_data["product_price"])
    assert pd.api.types.is_numeric_dtype(cleaned_data["product_rating"])
    assert pd.api.types.is_numeric_dtype(
        cleaned_data["product_reviews_count"]
    )

    invalid_price_product = cleaned_data[
        cleaned_data["product_id"] == "P002"
    ].iloc[0]

    assert pd.isna(invalid_price_product["product_price"])


def test_timestamp_parsing_uses_utc():
    cleaned_data = clean_data(create_sample_data())

    assert isinstance(
        cleaned_data["crawl_timestamp"].dtype,
        pd.DatetimeTZDtype,
    )

    assert str(cleaned_data["crawl_timestamp"].dt.tz) == "UTC"


def test_data_quality_flags():
    cleaned_data = clean_data(create_sample_data())

    valid_product = cleaned_data[
        cleaned_data["product_id"] == "P001"
    ].iloc[0]

    invalid_product = cleaned_data[
        cleaned_data["product_id"] == "P003"
    ].iloc[0]

    assert bool(valid_product["is_valid_price"]) is True
    assert bool(valid_product["is_valid_rating"]) is True
    assert bool(valid_product["is_valid_reviews_count"]) is True

    assert bool(invalid_product["is_valid_price"]) is False
    assert bool(invalid_product["is_valid_rating"]) is False
    assert bool(invalid_product["is_valid_reviews_count"]) is False
