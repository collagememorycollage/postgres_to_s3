import boto3
import csv 
import configparser 
import psycopg2
from botocore.config import Config

parser = configparser.ConfigParser()

parser.read("pipeline.conf")

pg_dbname = parser.get("postgres_config", "database")
pg_user = parser.get("postgres_config", "username")
pg_host = parser.get("postgres_config", "host")
pg_port = parser.get("postgres_config", "port")
pg_password = parser.get("postgres_config", "password")


print(pg_dbname, pg_user, pg_host, pg_port, pg_password)

try:
    conn = psycopg2.connect(
        dbname=pg_dbname,
        host=pg_host,
        user=pg_user,
        password=pg_password,
        port=pg_port
    )
except:
    print("Unable connect")

m_query = "SELECT * FROM Orders;"
local_filename = "order_extract.csv"

m_cursor = conn.cursor()
m_cursor.execute(m_query)
results = m_cursor.fetchall()

fp.close()
m_cursor.close()
conn.close()

mi_endpoint = parser.get("minio_config", "endpoint")
mi_user = parser.get("minio_config", "username")
mi_port = parser.get("minio_config", "port")
mi_password = parser.get("minio_config", "password")
print(mi_endpoint, mi_user, mi_port, mi_password)

s3 = boto3.client(
    "s3",
    endpoint_url=mi_endpoint,
    aws_access_key_id=mi_user,
    aws_secret_access_key=mi_password,
    config=Config(signature_version="s3v4"),
    region_name="us-east-1",
)

s3_file = local_filename

local_filename = "order_extract.csv"
bucket_name = "minio-dev-bucket"
object_name = "order_extract"  

s3 = boto3.client(
    's3',
    endpoint_url=mi_endpoint,
    aws_access_key_id=mi_user,
    aws_secret_access_key=mi_password,
    region_name='us-east-1'
)

s3.upload_file(
    'order_extract.csv',
    'minio-dev-bucket',
    'order_extract.csv'
)
