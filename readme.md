\# Hospital Quality Data Pipeline



Cleans CMS hospital data with Python, loads it into PostgreSQL and analyses it with SQL.



Data: \[CMS Hospital General Information](https://data.cms.gov/provider-data/dataset/xubh-q36u), downloaded December 27, 2026.



Flow: CSV -> pandas (clean) -> PostgreSQL -> SQL analysis



\## How to run

1\. Save the data as hospitals.csv

2\. pip install -r requirements.txt

3\. Create a PostgreSQL database named health

4\. py pipeline.py

5\. py load.py

6\. Run the queries in analysis.sql



\## Findings (unrated hospitals excluded from averages)

\- Utah had the highest average rating (4.24) among states with 20+ rated hospitals.

\- Acute Care Hospitals are the largest group (3,094 of 5,435).

\- Veterans Health Administration hospitals averaged 4.16; proprietary hospitals 2.79.

