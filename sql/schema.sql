-- sales_data table (detail level)
CREATE TABLE IF NOT EXISTS sales_data (
  row_id INTEGER,
  order_id TEXT,
  order_date TEXT,
  ship_date TEXT,
  ship_mode TEXT,
  customer_id TEXT,
  customer_name TEXT,
  segment TEXT,
  country TEXT,
  city TEXT,
  state TEXT,
  postal_code TEXT,
  region TEXT,
  product_id TEXT,
  category TEXT,
  sub_category TEXT,
  product_name TEXT,
  sales REAL,
  quantity INTEGER,
  discount REAL,
  profit REAL,
  order_month TEXT,
  order_year INTEGER,
  profit_margin REAL,
  ship_days INTEGER
);

-- optional: KPI summary table
CREATE TABLE IF NOT EXISTS kpi_summary (
  kpi_name TEXT PRIMARY KEY,
  kpi_value REAL
);
