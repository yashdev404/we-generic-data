# We Generic Data

An end-to-end product data engineering and analytics project built with Python, Pandas, PostgreSQL, SQL, Streamlit, and Plotly.

The project transforms raw product catalogue data into a cleaned, structured PostgreSQL database and presents insights through an interactive analytics dashboard.

## Project Overview

**We Generic Data** demonstrates a practical data pipeline, from raw dataset ingestion and data cleaning to database storage, SQL analytics, and visualization.

### Key Features

- Data ingestion from a raw TSV dataset.
- Data cleaning and standardization using Pandas.
- Duplicate removal and missing-value handling.
- Numeric conversion and timestamp normalization.
- Data quality validation flags.
- PostgreSQL database integration.
- SQL-based product analytics.
- Interactive Streamlit dashboard.
- Automated ETL tests using Pytest.
- CSV export from the dashboard.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Pandas | Data processing and cleaning |
| PostgreSQL | Relational database |
| SQLAlchemy | Database connectivity |
| SQL | Data analysis |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Pytest | Automated testing |

## Architecture

```text
Raw TSV Dataset
      |
      v
Python ETL Pipeline
      |
      v
Data Cleaning & Validation
      |
      v
Cleaned CSV Dataset
      |
      v
PostgreSQL Database
      |
      v
SQL Analytics
      |
      v
Streamlit Dashboard
      |
      v
Interactive Visualizations
```

## Project Structure

```text
we-generic-data/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── data_exploration.py
│
├── src/
│   ├── etl.py
│   └── load_to_database.py
│
├── sql/
│   └── analytics.sql
│
├── tests/
│   └── test_etl.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Data Processing

The ETL pipeline performs:

1. Raw TSV ingestion.
2. Column-name standardization.
3. Duplicate record removal.
4. Missing categorical value handling.
5. Numeric data conversion.
6. Timestamp parsing and UTC normalization.
7. Data quality checks for prices, ratings, and review counts.
8. Export of cleaned data to CSV.

### Data Quality Results

| Metric | Result |
|---|---:|
| Raw records | 5,010 |
| Cleaned records | 5,000 |
| Duplicate records removed | 10 |
| Valid prices | 4,958 |
| Valid ratings | 2,194 |
| Valid review counts | 3,346 |

## Dashboard

The Streamlit dashboard provides:

- Key product metrics.
- Product category distribution.
- Price distribution.
- Customer rating analysis.
- Searchable product explorer.
- CSV export.
- Light and dark themes.

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/yashdev404/we-generic-data.git
cd we-generic-data
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure database credentials

Create a `.env` file in the project root:

```env
DB_PASSWORD=your_postgresql_password
```

Configure PostgreSQL and create the `we_generic_data` database before running the database loader.

### 5. Run the ETL pipeline

```bash
python src/etl.py
```

### 6. Load data into PostgreSQL

```bash
python src/load_to_database.py
```

### 7. Run the dashboard

```bash
streamlit run app.py
```

### 8. Run automated tests

```bash
python -m pytest tests/test_etl.py -v
```

## Testing

The ETL pipeline currently has six automated tests covering:

- Duplicate removal.
- Column-name standardization.
- Missing categorical values.
- Numeric conversion.
- UTC timestamp parsing.
- Data quality validation.

**Current result: 6 tests passed.**

## Data Source and Limitations

The source file is a product catalogue dataset containing product information such as categories, brands, prices, descriptions, ratings, review counts, and crawl timestamps.

This project analyzes product catalogue data. It does not represent verified Walmart sales or transaction records.

The raw dataset is not included in this repository.

## Future Improvements

- Make database loading idempotent.
- Add stronger database constraints and validation.
- Expand SQL analytics.
- Improve pipeline logging and error handling.
- Add deployment support.
- Explore automated pipeline scheduling.

## Author

Developed as a hands-on data engineering and analytics project.

**GitHub:** [yashdev404](https://github.com/yashdev404)