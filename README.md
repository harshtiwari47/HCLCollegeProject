# Northstar Sales Intelligence

A responsive Sample Superstore dashboard built with Python's standard-library web server and vanilla JavaScript, CSS, and SVG charts. No JavaScript build step or runtime package installation is required.

## Run locally

From this directory, run:

```powershell
python serve.py
```

Then open [http://127.0.0.1:8000](http://127.0.0.1:8000).

## Published website

GitHub Pages publishes the static dashboard from the root of the `main` branch and automatically updates when the branch changes. The live dashboard is available at [https://harshtiwari47.github.io/HCLCollegeProject/](https://harshtiwari47.github.io/HCLCollegeProject/).

## Refresh dashboard data

The compact dashboard dataset is included in `data/sales.json`. To rebuild it from the workbook:

```powershell
python -m pip install -r requirements.txt
python scripts/prepare_data.py "C:\path\to\Sales_Analysis_Output.xlsx"
```

Only transaction, date, product, and business dimensions used by the dashboard are included. Customer names, IDs, and postal codes are excluded.

## Included interactions

- Filter the overview by year, region, category, and customer segment.
- Recalculate sales, profit, orders, units, margin, and average order value from the selected rows.
- Explore monthly trends, category mix, regional sales, and top products.
- Select or search for a product to see its filtered results and monthly sales.
- Export the current filtered transaction rows to CSV.

## Dataset notes

The dashboard is based on the supplied Sample Superstore workbook (2014–2017, 9,994 transaction rows). Negative-profit rows are retained as valid transactions. The supplied quality report reports no missing cells, duplicate row IDs, duplicate rows, invalid dates, or negative sales; it identifies 1,871 loss-making rows.

## Project deliverables

- `output/pdf/Sales_Performance_Project_Report.pdf` - project summary, findings, data quality notes, technical approach, and current website screenshots.
- `data/sales_dataset.csv` - the 9,994-row dashboard dataset in a spreadsheet-friendly format.
- `data/sales.json` - the matching dataset used by the website.
