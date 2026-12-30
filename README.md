# RustFS Data Lake Learning

A hands-on data engineering project exploring object storage, Python-based data pipelines, Parquet file formats, compression techniques, and multipart uploads using RustFS and Boto3.

## Project Overview

This project demonstrates how to:

- Connect Python applications to RustFS using Boto3.
- Create and manage object storage buckets.
- Upload CSV and Parquet files.
- Convert CSV datasets into Parquet format.
- Compare Snappy, GZIP, and ZSTD compression.
- Upload large files using multipart uploads.
- Store and organize data in RustFS.

## Technology Stack

- Python
- RustFS
- Docker
- Boto3
- Pandas
- PyArrow
- Python-dotenv
- Parquet

## Project Structure

```text
RustFS-Data-Lake-Learning/
│
├── main.py
├── config.py
├── convert_to_parquet.py
├── compare_compression.py
├── upload_parquet.py
├── upload_compressed.py
├── multipart_upload.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Start RustFS

Run RustFS using Docker Desktop and ensure the S3 API is accessible at:

`http://localhost:9000`

RustFS Console:

`http://localhost:9001`

### 2. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RustFS-Data-Lake-Learning
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
RUSTFS_ACCESS_KEY=your_access_key
RUSTFS_SECRET_KEY=your_secret_key
RUSTFS_ENDPOINT=http://localhost:9000
```

Never commit your actual `.env` file or credentials.

### 6. Run the project

```bash
python main.py
```

Other scripts:

```bash
python convert_to_parquet.py
python compare_compression.py
python upload_parquet.py
python upload_compressed.py
python multipart_upload.py
```

## Compression Experiment

The Superstore dataset was converted from CSV to Parquet and tested with three compression algorithms.

| Format | File Size | Size Reduction |
|---|---:|---:|
| Original CSV | 2233.72 KB | — |
| Snappy | 448.48 KB | 79.92% |
| GZIP | 327.51 KB | 85.34% |
| ZSTD | 354.14 KB | 84.15% |

In this experiment, GZIP achieved the smallest output, while Snappy and ZSTD provide alternative performance trade-offs.

## Multipart Upload Experiment

A 500 MB test file was uploaded to RustFS using Boto3's managed multipart upload.

Configuration:

- Multipart threshold: 100 MB
- Part size: 50 MB
- Maximum concurrency: 4
- Threaded uploads: Enabled

The uploaded object's size was verified using the S3 `head_object` operation.

## Learning Objectives

This project is part of a practical learning journey toward building data lake and data engineering workflows.

Future improvements may include:

- Dataset partitioning.
- Chunk-based processing.
- PyArrow dataset operations.
- Automated data pipelines.
- Data validation and metadata management.

## Author

**Maarij Abbas**

GitHub: https://github.com/maarijabbas37

LinkedIn: https://linkedin.com/in/maarij-abbas