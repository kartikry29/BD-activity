#!/usr/bin/env python3
"""Local customer behaviour and sales analytics using the supplied CSV dataset."""
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

def main():
    category_revenue = defaultdict(float)
    city_customers = defaultdict(set)
    city_units = defaultdict(int)
    hourly_orders = defaultdict(int)
    customer_orders = defaultdict(int)
    valid = invalid = 0

    with INPUT.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"OrderID", "CustomerID", "Category", "Product", "Quantity", "Price", "OrderDate", "City"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError("CSV columns do not match the documented 8-column schema.")
        for row in reader:
            try:
                qty, price = int(row["Quantity"]), float(row["Price"])
                if qty <= 0 or price <= 0 or not all(row[k].strip() for k in required):
                    raise ValueError("invalid row")
            except (ValueError, KeyError, AttributeError):
                invalid += 1
                continue
            valid += 1
            revenue = qty * price
            category_revenue[row["Category"]] += revenue
            city_customers[row["City"]].add(row["CustomerID"])
            city_units[row["City"]] += qty
            customer_orders[row["CustomerID"]] += 1
            hour = row["OrderDate"].split(" ")[-1].split(":")[0] if " " in row["OrderDate"] else "Unknown"
            hourly_orders[hour] += 1

    def write_rows(filename, headers, rows):
        with (OUT / filename).open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f); w.writerow(headers); w.writerows(rows)

    write_rows("category_revenue.csv", ["Category", "TotalRevenue"],
               sorted(category_revenue.items(), key=lambda x: x[1], reverse=True))
    write_rows("city_demand.csv", ["City", "UniqueCustomers", "UnitsSold"],
               [(c, len(city_customers[c]), city_units[c]) for c in sorted(city_units, key=city_units.get, reverse=True)])
    write_rows("peak_order_hours.csv", ["Hour", "Orders"],
               sorted(hourly_orders.items(), key=lambda x: x[1], reverse=True))
    write_rows("customer_order_frequency.csv", ["CustomerID", "OrderCount"],
               sorted(customer_orders.items(), key=lambda x: x[1], reverse=True))

    print(f"Valid records: {valid}; rejected records: {invalid}")
    print("\nTop categories by revenue:")
    for category, revenue in sorted(category_revenue.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"{category:18s} ₹{revenue:,.2f}")
    print("\nCity-wise demand:")
    for city in sorted(city_units, key=city_units.get, reverse=True):
        print(f"{city:18s} customers={len(city_customers[city]):3d}, units={city_units[city]}")
    print(f"\nCSV summaries saved in {OUT}")

if __name__ == "__main__":
    main()
