#!/usr/bin/env python3
"""Hadoop Streaming mapper: validate sales rows and emit category revenue."""
import csv
import sys

for row in csv.reader(sys.stdin):
    if not row or row[0].strip().lower() == "orderid":
        continue
    # Expected schema: OrderID,CustomerID,Category,Product,Quantity,Price,OrderDate,City
    if len(row) != 8:
        continue
    try:
        order_id, customer_id, category, product, qty_text, price_text, order_date, city = [
            value.strip() for value in row
        ]
        quantity = int(qty_text)
        price = float(price_text)
        if not all([order_id, customer_id, category, product, order_date, city]):
            continue
        if quantity <= 0 or price <= 0:
            continue
        print(f"{category}\t{quantity * price:.2f}")
    except (ValueError, TypeError):
        continue
