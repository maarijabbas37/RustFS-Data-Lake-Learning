
import pandas as pd
import os

# 1. Locate CSV file
csv_path = os.path.join(
    os.path.expanduser("~"),
    "OneDrive",
    "Desktop",
    "Sample - Superstore.csv"
)

# 2. Define Parquet output
parquet_path = "Sample - Superstore.parquet"

# 3. Read CSV
print("Reading CSV file...")
df = pd.read_csv(csv_path, encoding="cp1252")

print("CSV loaded successfully!")
print("Rows:", len(df))
print("Columns:", len(df.columns))

# 4. Convert CSV to Parquet
print("\nConverting to Parquet...")

df.to_parquet(
    parquet_path,
    engine="pyarrow",
    index=False
)

print("Conversion completed!")

# 5. Compare file sizes
csv_size = os.path.getsize(csv_path)
parquet_size = os.path.getsize(parquet_path)

print("\nFile Size Comparison:")
print("CSV:", round(csv_size / 1024, 2), "KB")
print("Parquet:", round(parquet_size / 1024, 2), "KB")

reduction = ((csv_size - parquet_size) / csv_size) * 100

print("Size reduction:", round(reduction, 2), "%")

# 6. Read Parquet file again
print("\nReading Parquet file...")

parquet_df = pd.read_parquet(parquet_path)

print("Parquet read successfully!")
print("Rows:", len(parquet_df))
print("Columns:", len(parquet_df.columns))

print("\nFirst 5 records:")
print(parquet_df.head())
