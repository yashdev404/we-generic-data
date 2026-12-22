import pandas as pd

# 1. Load dataset
file_path = "data/raw/walmart_revised.tsv"

df = pd.read_csv(file_path, sep="\t")

# 2. Dataset dimensions
print("\n--- DATASET SHAPE ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 3. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Duplicate records
print("\n--- DUPLICATES ---")
print(df.duplicated().sum())

# 5. Product price statistics
print("\n--- PRICE STATISTICS ---")
print(df["Product Price"].describe())

# 6. Brand analysis
print("\n--- TOP 10 BRANDS ---")
print(df["Product Brand"].value_counts().head(10))

# 7. Rating statistics
print("\n--- PRODUCT RATINGS ---")
print(df["Product Rating"].describe())

# 8. Timestamp inspection
print("\n--- TIMESTAMP SAMPLES ---")
print(df["Crawl Timestamp"].head(10))