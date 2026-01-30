from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "db" / "sales.db"

with sqlite3.connect(DB_PATH) as conn:
    print(conn.execute("SELECT COUNT(*) FROM sales_data;").fetchone())
    print(conn.execute("SELECT kpi_name, kpi_value FROM kpi_summary;").fetchall()[:10])
