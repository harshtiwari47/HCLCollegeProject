"""Create the privacy-conscious dashboard data from Sales_Analysis_Output.xlsx.

Usage: python scripts/prepare_data.py [path/to/Sales_Analysis_Output.xlsx]
Only product and transaction fields used by the dashboard are exported. Customer
names, customer IDs, postal codes, and street-level details are excluded.
"""
from datetime import date, datetime
import json
import csv
from pathlib import Path
import sys

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Downloads" / "Sales_Analysis_Output.xlsx"
OUTPUT = ROOT / "data" / "sales.json"
CSV_OUTPUT = ROOT / "data" / "sales_dataset.csv"
FIELDS = {
    "Order ID": "order_id", "Order Date": "order_date", "Region": "region",
    "Category": "category", "Sub-Category": "sub_category", "Product Name": "product",
    "Sales": "sales", "Profit": "profit", "Quantity": "quantity", "Segment": "segment",
}


def date_text(value):
    if isinstance(value, (datetime, date)):
        return value.strftime("%Y-%m-%d")
    return str(value)[:10]


def main():
    if not SOURCE.is_file():
        raise SystemExit(f"Workbook not found: {SOURCE}")
    workbook = load_workbook(SOURCE, read_only=True, data_only=True)
    sheet = workbook["Cleaned_Data"]
    headers = next(sheet.iter_rows(min_row=1, max_row=1, values_only=True))
    positions = {name: headers.index(name) for name in FIELDS}
    rows = []
    for values in sheet.iter_rows(min_row=2, values_only=True):
        order_date = date_text(values[positions["Order Date"]])
        item = {target: values[positions[source]] for source, target in FIELDS.items()}
        item["order_date"] = order_date
        item["year"] = int(order_date[:4])
        item["month"] = order_date[:7]
        item["sales"] = round(float(item["sales"] or 0), 4)
        item["profit"] = round(float(item["profit"] or 0), 4)
        item["quantity"] = int(item["quantity"] or 0)
        rows.append(item)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps({"source": "Sample Superstore · Sales_Analysis_Output.xlsx", "rows": rows}, separators=(",", ":")), encoding="utf-8")
    with CSV_OUTPUT.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows):,} transaction rows to {OUTPUT} and {CSV_OUTPUT}")


if __name__ == "__main__":
    main()
