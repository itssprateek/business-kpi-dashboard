from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw_path = ROOT / "data" / "raw" / "superstore.csv"

df = pd.read_csv(raw_path, encoding="cp1252")
print(df.columns)
print(df.shape)
print(df.head(3))
