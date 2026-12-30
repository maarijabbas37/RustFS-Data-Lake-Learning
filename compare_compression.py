import pandas as pd
import os

# 1. CSV file location
csv_path = os.path.join(
    os.path.expanduser("~"),
    "OneDrive",
    "Desktop",
    "Sample - Superstore.csv"
)

# 2. Read CSV
print("Reading CSV...")
df = pd.read_csv(csv_path, encoding="cp1252")

print("Rows:", len(df))
print("Columns:", len(df.columns))

# 3. Define compression techniques
compressions = ["snappy", "gzip", "zstd"]

results = []

# 4. Convert using each compression
for compression in compressions:

    output_file = f"superstore_{compression}.parquet"

    print(f"\nCreating {compression.upper()} file...")

    df.to_parquet(
        output_file,
        engine="pyarrow",
        compression=compression,
        index=False
    )

    # Calculate file size
    size_kb = os.path.getsize(output_file) / 1024

    results.append({
        "Compression": compression.upper(),
        "File Size (KB)": round(size_kb, 2)
    })

# 5. Display comparison
print("\n--- COMPRESSION COMPARISON ---")

for result in results:
    print(
        result["Compression"],
        ":", result["File Size (KB)"], "KB"
    )

# 6. Calculate original CSV size
csv_size = os.path.getsize(csv_path) / 1024

print("\nOriginal CSV:", round(csv_size, 2), "KB")