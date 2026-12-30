@echo off
REM Run these commands in a Hadoop-enabled Windows environment.
hdfs dfs -mkdir -p /ecommerce/raw
hdfs dfs -mkdir -p /ecommerce/processed
hdfs dfs -put -f data/sales_data.csv /ecommerce/raw/sales_data.csv
hdfs dfs -ls /ecommerce/raw
REM Submit the Streaming job using the Hadoop Streaming JAR path configured on your system.
