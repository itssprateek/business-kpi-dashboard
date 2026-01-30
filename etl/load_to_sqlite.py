from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed" / "clean_superstore.csv"
DB_PATH = ROOT / "data" / "db" / "sales.db"
SCHEMA = ROOT / "sql" / "schema.sql"

def main():
    # 1) read processed file
    df = pd.read_csv(PROCESSED)

    # 2) create DB folder if missing
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    # 3) connect + create tables
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.executescript(SCHEMA.read_text(encoding="utf-8"))

        # 4) load data (replace each run)
        df.to_sql("sales_data", conn, if_exists="replace", index=False)

        # 5) optional KPI summary
        kpis = {
            "total_revenue": float(df["sales"].sum()),
            "total_profit": float(df["profit"].sum()),
            "total_orders": float(df["order_id"].nunique()),
            "avg_order_value": float(df.groupby("order_id")["sales"].sum().mean())
        }
        kpi_df = pd.DataFrame(
            [{"kpi_name": k, "kpi_value": v} for k, v in kpis.items()]
        )
        kpi_df.to_sql("kpi_summary", conn, if_exists="replace", index=False)

        # 6) sanity checks
        rows = conn.execute("SELECT COUNT(*) FROM sales_data;").fetchone()[0]
        print("✅ DB created:", DB_PATH)
        print("✅ sales_data rows:", rows)
        print("✅ kpi_summary rows:", len(kpi_df))

if __name__ == "__main__":
    main()
