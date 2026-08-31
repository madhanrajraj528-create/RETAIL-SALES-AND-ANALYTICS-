import sqlite3
from pathlib import Path
from src.dashboard import build_dashboard

def test_dashboard_contains_kpis_and_sections(tmp_path):
    db=tmp_path/'sales.db'
    with sqlite3.connect(db) as con:
        con.execute('CREATE TABLE sales (region TEXT, category TEXT, revenue REAL, order_date TEXT)')
        con.executemany('INSERT INTO sales VALUES (?,?,?,?)',[('North','Books',100,'2024-01-01'),('South','Sports',250,'2024-02-01')])
    out=tmp_path/'dashboard.html'; build_dashboard(db,out); text=out.read_text()
    assert 'Retail Sales Dashboard' in text
    assert 'Revenue by region' in text
    assert '$350.00' in text
    assert '2024-02' in text
