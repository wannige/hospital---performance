# Hospital performance status report: golden staph bloodstream infections

A small reporting project: Python cleaning, a SQLite database with SQL queries, and a Power BI dashboard.

![Dashboard](dashboard/screenshot.png)

## Data
AIHW MyHospitals, healthcare-associated *Staphylococcus aureus* bloodstream infections (SABSI) data extract, data as of 9 December 2026. Source: Australian Institute of Health and Welfare.

## Steps
1. `clean_and_load.py` finds the header row, turns codes such as `NA`, `NP` and `<5,000` into missing values, drops 2010-11 (not comparable) and checks for duplicates.
2. The data is loaded into SQLite. `sql/schema.sql` adds target, variance and status.
3. `sql/queries.sql` summarises national, state, hospital and data-quality results.
4. The status table is exported to CSV and loaded into Power BI.

Run: `pip install pandas openpyxl`, then `python clean_and_load.py`.

## Findings, 2024-25
- National rate: 0.74 per 10,000 patient days, within the 1.0 benchmark.
- ACT rate: 0.99, within the benchmark and the highest of the states and territories.
- Of 236 hospitals with a published rate, 187 were at or below 1.0 and 49 were above it.

## Limitations
- The national benchmark is for public hospitals (2.0 before 2020-21, 1.0 after). The extract has no public/private field, so hospital results may include private hospitals.
- 425 of 661 hospital rates in 2024-25 are not published.
- Rates based on few cases can change sharply from year to year.
- ACT 2022-23 data may be affected by the introduction of the Digital Health Record.
- Hospitals differ in patient mix, so rankings should be read with caution.

## Reporting structure
Unit, period, actual, target, variance and status. The same layout could be applied to project reporting (project, period, actual, budget or milestone, variance, status).
