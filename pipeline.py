import pandas as pd

df = pd.read_csv("hospitals.csv", dtype=str)
df.columns = df.columns.str.strip().str.lower().str.replace(r"\W+", "_", regex=True)
df = df.drop_duplicates(subset="facility_id")
df["hospital_overall_rating"] = pd.to_numeric(df["hospital_overall_rating"], errors="coerce")
df.to_csv("hospitals_clean.csv", index=False)
print("Saved", len(df), "rows")