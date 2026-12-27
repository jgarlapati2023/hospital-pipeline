from getpass import getpass
import pandas as pd
from sqlalchemy import create_engine, URL

df = pd.read_csv("hospitals_clean.csv", dtype=str)
df["hospital_overall_rating"] = pd.to_numeric(df["hospital_overall_rating"])

url = URL.create(
    "postgresql+pg8000",
    username="postgres",
    password=getpass("PostgreSQL password: "),
    host="localhost",
    port=5432,
    database="health",
)

df.to_sql("hospitals", create_engine(url), if_exists="replace", index=False)
print("Loaded", len(df), "rows into PostgreSQL")