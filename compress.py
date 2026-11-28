"""Shrink the big event-data file so it can be uploaded to GitHub.

Run:  python compress.py
Input : World Cup U17.xlsx (or World Cup U17.csv if there is no xlsx)
Output: World Cup U17.csv.gz  (this is what the Streamlit app loads)

The qualifier/* and Unnamed columns are dropped because the app never uses them
(this is what makes the file go from ~65 MB to a few MB).
"""
import os
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
XLSX = os.path.join(BASE, "World Cup U17.xlsx")
CSV = os.path.join(BASE, "World Cup U17.csv")
OUT = os.path.join(BASE, "World Cup U17.csv.gz")

if os.path.exists(XLSX):
    print("Reading", XLSX)
    df = pd.read_excel(XLSX)
elif os.path.exists(CSV):
    print("Reading", CSV)
    try:
        df = pd.read_csv(CSV, low_memory=False)
    except UnicodeDecodeError:
        df = pd.read_csv(CSV, encoding="latin1", low_memory=False)
else:
    raise FileNotFoundError("Put 'World Cup U17.xlsx' next to compress.py")

drop = [c for c in df.columns if str(c).startswith("qualifier/") or str(c).startswith("Unnamed")]
df = df.drop(columns=drop)

df.to_csv(OUT, compression="gzip", index=False, encoding="utf-8")
print(f"Saved {OUT}  rows={len(df):,}  cols={len(df.columns)}  size={os.path.getsize(OUT)/1e6:.1f} MB")
