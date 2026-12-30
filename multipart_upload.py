
import os
import time

from config import s3, BUCKET_NAME
from boto3.s3.transfer import TransferConfig

# File details
file_path = "test-500mb.bin"
object_name = "large-files/test-500mb.bin"

# Check whether file exists
if not os.path.exists(file_path):
    print("ERROR: File not found:", file_path)
    exit()

# Get file size
file_size = os.path.getsize(file_path)

print(f"File size: {file_size / (1024 ** 2):.2f} MB")

# Multipart upload configuration
transfer_config = TransferConfig(
    multipart_threshold=100 * 1024 * 1024,
    multipart_chunksize=50 * 1024 * 1024,
    max_concurrency=4,
    use_threads=True
)

uploaded = 0

# Upload progress callback
def progress_callback(bytes_transferred):
    global uploaded

    uploaded += bytes_transferred
    percentage = (uploaded / file_size) * 100

    print(
        f"\rUploaded: {percentage:.2f}% "
        f"({uploaded / (1024 ** 2):.2f} MB)",
        end=""
    )


# Start multipart upload
print("\nStarting multipart upload...")

start_time = time.time()

s3.upload_file(
    file_path,
    BUCKET_NAME,
    object_name,
    Config=transfer_config,
    Callback=progress_callback
)

end_time = time.time()

print("\n\nUpload completed successfully!")
print(f"Time taken: {end_time - start_time:.2f} seconds")

# Verify uploaded object
response = s3.head_object(
    Bucket=BUCKET_NAME,
    Key=object_name
)

print(
    f"RustFS stored size: "
    f"{response['ContentLength'] / (1024 ** 2):.2f} MB"
)
