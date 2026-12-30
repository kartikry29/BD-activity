#!/usr/bin/env bash
set -euo pipefail
# Run from the project root on a machine with Hadoop configured.
hdfs dfs -mkdir -p /ecommerce/raw
hdfs dfs -mkdir -p /ecommerce/processed
hdfs dfs -put -f data/sales_data.csv /ecommerce/raw/sales_data.csv
hdfs dfs -ls /ecommerce/raw

STREAMING_JAR="${HADOOP_HOME}/share/hadoop/tools/lib/hadoop-streaming-*.jar"
hadoop jar $STREAMING_JAR \
  -files mapper.py,reducer.py \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py" \
  -input /ecommerce/raw/sales_data.csv \
  -output /ecommerce/processed/category_revenue

hdfs dfs -cat /ecommerce/processed/category_revenue/part-*
