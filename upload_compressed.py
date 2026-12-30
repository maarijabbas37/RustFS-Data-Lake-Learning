
import os

from config import s3, BUCKET_NAME

# Files to upload
files = [
    "superstore_snappy.parquet",
    "superstore_gzip.parquet",
    "superstore_zstd.parquet"
]

for file_name in files:

    if not os.path.exists(file_name):
        print(f"File not found: {file_name}")
        continue

    object_name = f"compressed/{file_name}"

    print(f"\nUploading: {file_name}")

    s3.upload_file(
        file_name,
        BUCKET_NAME,
        object_name
    )

    print(f"Uploaded successfully: {object_name}")

print("\nAll available compressed files processed!")
