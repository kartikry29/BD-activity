# E-Commerce Customer Behavior & Sales Analytics Using Hadoop

Mini-project source based on the uploaded report (Sharnbasva University, CSE, 2026–2027).

## Project workflow
1. Raw transaction CSV (`data/sales_data.csv`)
2. HDFS storage at `/ecommerce/raw`
3. Hadoop Streaming mapper validates rows and emits category revenue
4. Hadoop Streaming reducer totals revenue per category
5. Apache Hive external table supports business queries
6. Local analytics script creates category, city, peak-hour and customer-frequency summaries

## Dataset schema
`OrderID,CustomerID,Category,Product,Quantity,Price,OrderDate,City`

The included CSV is synthetic sample data for demonstration, not real customer information.

## Run locally (no Hadoop required)
Requires Python 3.9+; no third-party packages are needed.

```bash
python run_streaming_locally.py
python analytics.py
```

The local runner sorts mapper output to simulate Hadoop's shuffle/sort phase before invoking the reducer. Outputs are saved in `outputs/`.

## Run on Hadoop
1. Install/configure Hadoop and ensure `HADOOP_HOME` is set.
2. Ensure Hadoop Streaming is available under `$HADOOP_HOME/share/hadoop/tools/lib/`.
3. From this project directory run:

```bash
chmod +x mapper.py reducer.py run_hadoop.sh
./run_hadoop.sh
```

4. Create the Hive table and run the analytical queries:

```bash
hive -f hive_queries.sql
```

The Hive table uses all eight columns in the report's CSV schema. The source report's partial table definition omitted `customer_id` and `category` even though later queries refer to them; this project aligns the table schema with the stated dataset columns and queries.

## Files
- `mapper.py` — validates records and emits category/revenue key-value pairs.
- `reducer.py` — sums revenue by category.
- `run_streaming_locally.py` — tests the mapper/reducer locally.
- `analytics.py` — local customer and sales summary generation.
- `hive_queries.sql` — Hive external table and analytical queries.
- `run_hadoop.sh`, `run_hadoop_windows.bat` — Hadoop command examples.
- `data/sales_data.csv` — generated sample dataset.

## Important
The uploaded report contains formatting/copying errors in the displayed mapper/reducer snippets. These files are corrected into runnable Python Streaming scripts while retaining the report's eight-column dataset and category revenue aggregation objective. Hadoop/Hive execution requires a separately installed and configured Hadoop environment.
