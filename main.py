from config import s3, BUCKET_NAME

# Check whether bucket exists
try:
    s3.head_bucket(Bucket=BUCKET_NAME)
    print(f"Bucket '{BUCKET_NAME}' already exists.")

except Exception as e:
    print("Bucket check failed:", e)

# List stored files
print("\nFiles currently stored in bucket:")

response = s3.list_objects_v2(Bucket=BUCKET_NAME)

if "Contents" in response:
    for obj in response["Contents"]:
        print(obj["Key"], "-", obj["Size"], "bytes")
else:
    print("Bucket is empty.")