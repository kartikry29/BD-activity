#!/usr/bin/env python3
"""Run mapper and reducer locally to test the Hadoop Streaming logic without a cluster."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
data = root / "data" / "sales_data.csv"
mapper = root / "mapper.py"
reducer = root / "reducer.py"

with data.open("r", encoding="utf-8") as source:
    mapped = subprocess.run(
        [sys.executable, str(mapper)], stdin=source, capture_output=True,
        text=True, check=True
    ).stdout.splitlines()

# Hadoop sorts mapper output by key before sending values to a reducer.
sorted_intermediate = "\n".join(sorted(mapped)) + "\n"
result = subprocess.run(
    [sys.executable, str(reducer)], input=sorted_intermediate,
    capture_output=True, text=True, check=True
).stdout

out = root / "outputs" / "category_revenue.txt"
out.write_text(result, encoding="utf-8")
print("Category revenue totals:")
print(result, end="")
print(f"\nSaved to: {out}")
