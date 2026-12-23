"""Clean the AIHW SABSI extract, load it into SQLite, run the queries, export CSV for Power BI.
Run from the project folder:  python clean_and_load.py
"""
import sqlite3
from pathlib import Path
import pandas as pd

SOURCE = Path("data/myhosp-healthcare-associated-infections-sab-data-extract.xlsx")
Path("out").mkdir(exist_ok=True)

# 1. Read: find the header row, because notes sit above the table
raw = pd.read_excel(SOURCE, header=None)
header = raw.index[raw[0] == "Reporting unit"][0]
df = raw.iloc[header + 1:, [0, 1, 2, 3, 4, 5, 7, 9, 11, 12]].copy()
df.columns = ["unit", "unit_type", "state", "peer_group", "period",
              "case_type", "cases", "patient_days", "rate", "caution_flag"]
df = df.dropna(subset=["unit", "period"])

# 2. Clean: text codes (NA, NP, -, <5,000) become missing values
for col in ["cases", "patient_days", "rate"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
df["case_type"] = df["case_type"].map({
    "All staphylococcus aureus": "All",
    "Methicillin-resistant staphylococcus aureus": "MRSA",
    "Methicillin-sensitive staphylococcus aureus": "MSSA"})
assert df["case_type"].notna().all(), "Unexpected case type"
df["start_year"] = df["period"].str[:4].astype(int)
df = df[df["start_year"] >= 2011]          # 2010-11 is not comparable (source note)
df["caution_flag"] = df["caution_flag"].fillna("")
assert not df.duplicated(["unit", "unit_type", "period", "case_type"]).any(), "Duplicate rows"

# 3. Load into SQLite and build the reporting view
con = sqlite3.connect("out/performance.db")
df.to_sql("performance", con, if_exists="replace", index=False)
con.executescript(Path("sql/schema.sql").read_text())

# 4. Run the queries
for query in Path("sql/queries.sql").read_text().split(";"):
    if query.strip():
        print("\n" + query.strip().splitlines()[0])
        print(pd.read_sql(query, con).head(20).to_string(index=False))

# 5. Export for Power BI
out = pd.read_sql("SELECT * FROM v_status", con)
out.to_csv("out/performance_status.csv", index=False, encoding="utf-8-sig")
print("\nRows exported:", len(out))
con.close()
