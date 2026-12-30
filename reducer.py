#!/usr/bin/env python3
"""Hadoop Streaming reducer: sum revenue for each category."""
import sys

current_category = None
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        category, revenue_text = line.split("\t", 1)
        revenue = float(revenue_text)
    except ValueError:
        continue

    if category == current_category:
        total_revenue += revenue
    else:
        if current_category is not None:
            print(f"{current_category}\t{total_revenue:.2f}")
        current_category = category
        total_revenue = revenue

if current_category is not None:
    print(f"{current_category}\t{total_revenue:.2f}")
