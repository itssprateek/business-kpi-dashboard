# Copilot Instructions for Business KPI Dashboard

## Project Architecture

This is an **end-to-end ETL + Analytics pipeline** transforming raw Superstore sales data into KPIs for Power BI visualization. Three-stage processing:

1. **Data Cleaning** (`etl/01_clean_kpi.py`): CSV → pandas DataFrame with normalization
2. **Database Loading** (`etl/load_to_sqlite.py`): DataFrame → SQLite with KPI aggregation
3. **Visualization**: SQLite feeds Power BI dashboard (`dashboard/` - empty, user-managed)

## Critical File Functions

| File | Purpose | Key Pattern |
|------|---------|------------|
| `etl/01_clean_kpi.py` | CSV ingestion & feature engineering | Uses `Path(__file__).resolve().parents[1]` for root-relative paths; encodes with `cp1252` |
| `etl/load_to_sqlite.py` | Database creation & KPI computation | Executes SQL schema first, replaces tables on each run with `if_exists="replace"` |
| `sql/schema.sql` | Two-table schema: `sales_data` (detail), `kpi_summary` (aggregates) | No foreign keys enforced; dates stored as TEXT |
| `data/raw/superstore.csv` | Input dataset (public Superstore data) | Requires `cp1252` encoding due to special chars |

## Data Flow & Key Transformations

```
raw/superstore.csv 
  → [01_clean_kpi.py]
    • Normalize columns: lowercase, remove spaces
    • Parse dates: order_date, ship_date → datetime
    • Drop nulls in critical fields (order_date, sales, profit, quantity)
    • **Feature engineering**: order_month, order_year, profit_margin, ship_days
    • Output: processed/clean_superstore.csv

processed/clean_superstore.csv
  → [load_to_sqlite.py]
    • Load schema from sql/schema.sql
    • Replace sales_data table completely
    • Compute KPIs: total_revenue, total_profit, total_orders, avg_order_value
    • Output: data/db/sales.db
```

## Developer Workflows

### Running ETL Pipeline
```bash
# Step 1: Clean raw data
python etl/01_clean_kpi.py

# Step 2: Load to SQLite & compute KPIs
python etl/load_to_sqlite.py
```

### Quick Validation
- `etl/test_load.py`: Inspect raw CSV (first 3 rows)
- `etl/test_validation.py`: Validate column names & shape
- `etl/test_db.py`: Query final row counts & KPI values

## Code Conventions

1. **Path Management**: Always use `Path(__file__).resolve().parents[1]` to get project root; prevents path errors across environments
2. **Null Handling**: Drop nulls only in **critical fields** (`order_date`, `sales`, `profit`, `quantity`); allows downstream handling of optional fields
3. **Numeric Conversion**: Use `pd.to_numeric(..., errors="coerce")` to silently convert invalid values to NaN, then drop those rows
4. **Date Parsing**: Store as TEXT in SQLite (not native DATE) for flexibility; parse with `pd.to_datetime()`; handle coercion errors
5. **CSV Encoding**: All Superstore CSVs use `cp1252` encoding (not utf-8) — critical for special characters
6. **Table Replacement**: Use `if_exists="replace"` in `to_sql()` for idempotent ETL re-runs

## Integration Points

- **SQL Schema → Python**: `SCHEMA.read_text()` reads schema.sql and executes full script before data load
- **Pandas → SQLite**: `df.to_sql()` auto-creates schema if missing; always enable `PRAGMA foreign_keys = ON;`
- **Feature Engineering**: Computed columns in Python ETL (not SQL views) — order_month, profit_margin, etc. are materialized in `sales_data`

## When Extending the Pipeline

- **Add metrics to KPI**: Edit `load_to_sqlite.py` `kpis` dict; no schema changes needed
- **New data transformations**: Add steps in `01_clean_kpi.py` before CSV output (print sanity checks for validation)
- **Dashboard queries**: Use `sales_data` directly; leverage pre-computed `profit_margin` and `order_month` fields
- **Schema changes**: Update `sql/schema.sql` AND adjust column handling in `01_clean_kpi.py`

## Testing Mindset

Tests are **exploratory**, not comprehensive**:
- `test_*.py` files print output (no assertions) — use for manual validation
- Run tests after pipeline changes to spot data shape/type issues early
- Check sanity checks printed in `01_clean_kpi.py` (missing %, date range, numeric bounds)
