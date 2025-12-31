import csv 
import boto3
import psycopg2
import configparser

parser = configparser.ConfigParser()
parser.read("pipeline.conf")

dbname = parser.get("postgres_config", "database")
user = parser.get("postgres_config", "username")
password = parser.get("postgres_config", "password")
host = parser.get("postgres_config", "host")
port = parser.get("postgres_config", "port")  # string is fine

conn = psycopg2.connect(
    dbname=dbname,
    user=user,
    password=password,
    host=host,
    port=port
)

m_query = "SELECT * FROM Orders;"
m_cursor = conn.cursor()

m_cursor.execute(m_query)
result = m_cursor.fetchall()

with open(local_filename, 'w') as fp:
    csv_w = csv.writer(fp, delimiter='|')
    csv_w.writerows(result)

fp.close()
m_cursor.close()
conn.close()

mi_endpoint = parser.get("minio_config", "endpoint")
mi_user = parser.get("minio_config", "username")
mi_port = parser.get("minio_config", "port")
mi_password = parser.get("minio_config", "password")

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
    local_filename,
    bucket_name,
    object_name
)
