# Stage 5 – SQL

[← Back to project overview](../../README.md)

**Code:** [`etap5_sql.ipynb`](../../etap5_sql.ipynb)

## Goal

Design a relational database, create tables with primary and foreign keys, load the data, and answer questions with SQL queries.

## Database

The data is stored in an SQLite database, `bank.db`. The CSV is first loaded into a helper table, `raw_data`, with `pandas.to_sql`. The four target tables are then filled from it with `INSERT ... SELECT`.

| Table | Columns (key fields) | Keys |
|---|---|---|
| `Klienci` | `id_klienta`, `age`, `job`, `marital`, `education` | PK `id_klienta` |
| `Konta_i_Kredyty` | `id_konta`, `id_klienta`, `balance`, `default_status`, `housing`, `loan` | PK `id_konta`, FK → `Klienci` |
| `Kampanie` | `id_kampanii`, `contact`, `poutcome`, `pdays`, `previous` | PK `id_kampanii` (unique combinations via `DISTINCT`) |
| `Kontakty` | `id_kontaktu`, `id_klienta`, `id_kampanii`, `day`, `month`, `duration`, `campaign`, `y` | PK `id_kontaktu`, FKs → `Klienci` and `Kampanie` |

**Relationships:** `Klienci` has one-to-many links to `Konta_i_Kredyty` and `Kontakty`. `Kampanie` has one-to-many links to `Kontakty`. `Kontakty` is therefore a linking table between clients and campaigns.

The ERD was drawn from DBML code (keys marked `pk` and `ref`).

## Queries

The first nine queries are the required types. Queries 11–13 are additional.

| # | Type | Purpose |
|---|---|---|
| 1 | `SELECT` | First 20 clients |
| 2 | `WHERE` | Accounts with balance above 5,000 |
| 3 | `ORDER BY` | 15 highest balances, descending |
| 4 | `GROUP BY` | Number of clients per job (12 groups) |
| 5 | `HAVING` | Jobs with more than 500 clients (11 groups; `unknown` filtered out) |
| 6 | `COUNT` | Total rows in `Kontakty` (see Known issues) |
| 7 | `AVG` | Average balance, rounded to 2 decimals |
| 8 | `SUM` | Total call duration in seconds and minutes (see Known issues) |
| 9 | `MIN` / `MAX` | Lowest balance (−8,019) and highest (102,127) |
| 10 | `JOIN` | Clients joined with their contacts (first 20 rows) |
| 11 | `JOIN`, `GROUP BY`, `HAVING` | Clients with more than 20 contacts (extra) |
| 12 | `WHERE`, `GROUP BY`, `ORDER BY`, `LIMIT` | Top three jobs by successful deposits (extra) |
| 13 | `CASE` | Monthly success rate with a conditional sum (extra) |

## Known issues

The `Kontakty` table is not loaded correctly. Query 6 returns **3,008,287** rows, but the dataset has 45,211 records, and the report's own summary says 45,211. The total call duration from query 8 (764,560,569 seconds) is about 65 times the true total of roughly 11.7 million seconds, which matches the mean duration of 258 seconds times 45,211 records.

The likely cause is duplicated rows created by the `JOIN` in the `INSERT ... SELECT` that populates `Kontakty`. Queries that count or sum over `Kontakty` (6, 8, 10–13) are affected. For example, the report gives the March success rate as 53.7% from this table, while the same month gives 52.0% in Stage 4 and Stage 3.

**Fix before final submission:** check that `COUNT(*)` on `Kontakty` returns 45,211, confirm that `Kampanie` has one row per unique combination, and rerun the inserts.

## Learning outcomes

Designing keys, joining tables, grouping with `HAVING`, and using `CASE` for conditional aggregation. The known issue above also shows why counting rows after each load matters.
