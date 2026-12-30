
import os

from config import s3, BUCKET_NAME

file_path = "Sample - Superstore.parquet"
object_name = "Sample - Superstore.parquet"

if not os.path.exists(file_path):
    print(f"ERROR: File not found: {file_path}")
    exit()

print(f"Uploading: {file_path}")

s3.upload_file(
    file_path,
    BUCKET_NAME,
    object_name
)

print("Upload completed successfully!")

# Verify uploaded file
response = s3.head_object(
    Bucket=BUCKET_NAME,
    Key=object_name
)

print(
    f"RustFS stored size: "
    f"{response['ContentLength'] / 1024:.2f} KB"
)
