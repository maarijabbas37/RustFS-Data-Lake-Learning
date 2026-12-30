import os
import boto3
from dotenv import load_dotenv
from botocore.config import Config

# Load credentials from .env
load_dotenv()

ACCESS_KEY = os.getenv("RUSTFS_ACCESS_KEY")
SECRET_KEY = os.getenv("RUSTFS_SECRET_KEY")
ENDPOINT = os.getenv("RUSTFS_ENDPOINT")

# Create RustFS connection
s3 = boto3.client(
    "s3",
    endpoint_url=ENDPOINT,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
    region_name="us-east-1",
    config=Config(
        signature_version="s3v4",
        s3={"addressing_style": "path"}
    )
)

BUCKET_NAME = "company-data"