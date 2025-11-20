# %%
from google.cloud import storage
import pyarrow.parquet as pq
import gcsfs

PROJECT_ID = "fit-oasis-477005-j7"
BUCKET_NAME = f"yellow-taxi-trips-data-buckets" 
GCS_FOLDER = "dataset/trips/"

client = storage.Client(project=PROJECT_ID)
bucket = client.bucket(BUCKET_NAME)

blobs = bucket.list_blobs(prefix=GCS_FOLDER)
parquet_files = [blob.name for blob in blobs if blob.name.endswith(".parquet")]

fs = gcsfs.GCSFileSystem(project=PROJECT_ID)

total_rows = 0


for file in parquet_files:
    file_path = f"gs://{BUCKET_NAME}/{file}"
    with fs.open(file_path) as f:
        table = pq.read_table(f)
        total_rows += table.num_rows

print(f"Total number of rows in all Parquet files: {total_rows}")










# %%
