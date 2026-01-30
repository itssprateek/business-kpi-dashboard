from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]   # project root
path = ROOT / "data" / "raw" / "superstore.csv"

df = pd.read_csv(path, encoding="cp1252")
print(df.head(3))
