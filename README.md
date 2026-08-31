# Retail Sales and Analytics Dashboard

A portfolio-ready reporting layer for retail transaction data. This project turns a SQLite `sales` table into a self-contained responsive HTML dashboard with revenue KPIs, regional bars, category rankings, and monthly trends.

## Run

Generate a database with the companion [retail analytics pipeline](https://github.com/madhanrajraj528-create/SOFTWARE-DEVELOPMENT-PROJECT), then run:

```bash
python -m pip install -r requirements.txt
python src/dashboard.py --database ../SOFTWARE-DEVELOPMENT-PROJECT/artifacts/retail_sales.db --output artifacts/dashboard.html
```

Open `artifacts/dashboard.html` in a browser. The dashboard has no frontend build step and can be shared as a static HTML file.
