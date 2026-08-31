"""Generate a self-contained HTML retail analytics dashboard."""
from pathlib import Path
import argparse, csv, html, sqlite3
import pandas as pd

def build_dashboard(database: Path, output: Path) -> None:
    with sqlite3.connect(database) as con:
        region = pd.read_sql_query("SELECT region, ROUND(SUM(revenue),2) revenue, COUNT(*) orders FROM sales GROUP BY region ORDER BY revenue DESC", con)
        category = pd.read_sql_query("SELECT category, ROUND(SUM(revenue),2) revenue FROM sales GROUP BY category ORDER BY revenue DESC", con)
        monthly = pd.read_sql_query("SELECT substr(order_date,1,7) month, ROUND(SUM(revenue),2) revenue FROM sales GROUP BY month ORDER BY month", con)
        summary = pd.read_sql_query("SELECT ROUND(SUM(revenue),2) revenue, COUNT(*) orders, ROUND(AVG(revenue),2) avg_order FROM sales", con).iloc[0]
    def table(frame):
        return frame.to_html(index=False, classes='data', border=0)
    bars = ''.join(f'<div class="bar"><span>{html.escape(str(row.region))}</span><i style="width:{row.revenue/region.revenue.max()*100:.1f}%"></i><b>${row.revenue:,.0f}</b></div>' for row in region.itertuples())
    trend = ''.join(f'<tr><td>{html.escape(str(row.month))}</td><td>${row.revenue:,.2f}</td></tr>' for row in monthly.itertuples())
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Retail Sales Analytics</title><style>
    :root{{font-family:Inter,system-ui,sans-serif;color:#172b2d;background:#f4f7f6}}body{{max-width:1100px;margin:auto;padding:35px 20px}}h1{{font-size:clamp(2rem,5vw,4rem);letter-spacing:-.06em;margin:0}}.muted{{color:#667779}}.cards{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:28px 0}}.card,.panel{{background:white;border:1px solid #dfe8e5;border-radius:16px;padding:20px;box-shadow:0 8px 20px #18474d0b}}.card strong{{display:block;font-size:1.7rem;margin-top:8px}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}h2{{font-size:1.05rem}}.bar{{display:grid;grid-template-columns:70px 1fr 90px;gap:10px;align-items:center;margin:14px 0;font-size:.9rem}}.bar i{{display:block;height:12px;background:#159a8a;border-radius:99px}}.bar b{{text-align:right}}table{{width:100%;border-collapse:collapse}}td,th{{padding:9px;border-bottom:1px solid #e3eae8;text-align:left}}@media(max-width:700px){{.cards,.grid{{grid-template-columns:1fr}}}}</style></head><body><p class="muted">PORTFOLIO ANALYTICS</p><h1>Retail Sales Dashboard</h1><p class="muted">A generated business view of revenue, orders, and regional performance.</p><section class="cards"><div class="card">Revenue<strong>${summary.revenue:,.2f}</strong></div><div class="card">Orders<strong>{summary.orders:,}</strong></div><div class="card">Average order<strong>${summary.avg_order:,.2f}</strong></div></section><section class="grid"><div class="panel"><h2>Revenue by region</h2>{bars}</div><div class="panel"><h2>Category performance</h2>{table(category)}</div></section><section class="panel" style="margin-top:14px"><h2>Monthly trend</h2><table><tr><th>Month</th><th>Revenue</th></tr>{trend}</table></section></body></html>"""
    output.parent.mkdir(parents=True, exist_ok=True); output.write_text(page)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--database',type=Path,required=True); ap.add_argument('--output',type=Path,default=Path('artifacts/dashboard.html')); args=ap.parse_args(); build_dashboard(args.database,args.output); print(args.output)
if __name__ == '__main__': main()
