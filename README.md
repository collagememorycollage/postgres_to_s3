**Project Description**
![alt text](https://github.com/collagememorycollage/postgres_to_s3/blob/main/1.png)
The project aims to implement a service that exports data from a PostgreSQL database, converts it into CSV format, and uploads the resulting files to an S3-compatible MinIO object storage.

The solution provides an automated and reliable data export pipeline that can be used for analytics, data integration, and backup purposes.

1)Download:
```
git clone git@github.com:collagememorycollage/postgres_to_s3.git
```
2)Start:
```
docker compose up -d 
```
3)Infra start on this ports:
```
http://localhost:9001 - MinIO
http://localhost:8888 - Jupyter
http://localhost:5432 - PostgreSQL
```
