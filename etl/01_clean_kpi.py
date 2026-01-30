from pathlib import Path
import pandas as pd

# 1) Paths
ROOT = Path(__file__).resolve().parents[1]   # project root
RAW = ROOT / "data" / "raw" / "superstore.csv"
OUT = ROOT / "data" / "processed" / "clean_superstore.csv"

# 2) Load
df = pd.read_csv(RAW, encoding="cp1252")

print("Shape (rows, cols):", df.shape)
print(df.head(3))
# 3) Column names clean
df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

# 4) Strip whitespace from string columns
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].astype(str).str.strip()

# 5) Parse dates
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["ship_date"] = pd.to_datetime(df["ship_date"], errors="coerce")

# 6) Drop rows where key fields missing
df = df.dropna(subset=["order_date", "sales", "profit", "quantity"])

# 7) Ensure numeric
for col in ["sales", "profit", "discount", "quantity"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["sales", "profit", "quantity"])
# 8) Feature engineering for KPIs
df["order_month"] = df["order_date"].dt.to_period("M").astype(str)   # e.g. 2016-11
df["order_year"] = df["order_date"].dt.year
df["profit_margin"] = (df["profit"] / df["sales"]).replace([float("inf"), -float("inf")], 0)

# optional: shipping time
df["ship_days"] = (df["ship_date"] - df["order_date"]).dt.days
print("\n--- Sanity Checks ---")
print("Missing values % (top 10):")
print((df.isna().mean() * 100).sort_values(ascending=False).head(10))

print("\nDate range:", df["order_date"].min(), "to", df["order_date"].max())
print("Sales min/max:", df["sales"].min(), df["sales"].max())
print("Profit min/max:", df["profit"].min(), df["profit"].max())
print("Rows after cleaning:", df.shape)
OUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT, index=False)
print("\n Saved:", OUT)
