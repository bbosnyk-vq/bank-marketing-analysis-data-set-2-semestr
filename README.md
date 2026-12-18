# Bank Marketing Campaign Analysis

A multi-stage data analysis project based on the UCI *Bank Marketing* dataset, which contains data from a Portuguese bank's telemarketing campaign for term deposits. The project covers the full workflow: data inspection and cleaning, analysis with Pandas and NumPy, visualization, relational database design with SQL, machine learning with scikit-learn, and techniques for working with larger datasets.

**Author:** Bohdan Bosniuk (student no. 23899)
**Institution:** WSPiA in Lublin, 2026

## Dataset

- **Source:** [UCI Machine Learning Repository – Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) (file `bank-full.csv`, separator `;`)
- **Size:** 45,211 records, 17 columns. Each row is one client contacted about a term deposit.
- **Target variable:** `y` – whether the client opened a term deposit (`yes` / `no`). Only about 11.7% of clients said yes, so the classes are imbalanced.

### Research questions

1. How do the client's age and job affect the decision to open a deposit?
2. In which months was the campaign most effective?
3. Does the number of contacts with a client increase the chance of acceptance?

## Project stages

| # | Stage | Main tools | Code | Outcome |
|---|---|---|---|---|
| 1 | [Dataset](stages/01-dataset/README.md) | pandas | – | Dataset description, variables, research questions |
| 2 | [Data preparation](stages/02-data-preparation/README.md) | pandas | [`czyszczenie_danych.py`](czyszczenie_danych.py) | Quality checks, cleaned file |
| 3 | [Pandas and NumPy analysis](stages/03-pandas-numpy/README.md) | pandas, NumPy | [`etap3_analiza_danych.ipynb`](etap3_analiza_danych.ipynb) | Filtering, grouping, statistics, correlations |
| 4 | [Visualization](stages/04-visualization/README.md) | Matplotlib, Seaborn | [`etap4_wizualizacja.ipynb`](etap4_wizualizacja.ipynb) | Seven charts with interpretation |
| 5 | [SQL](stages/05-sql/README.md) | SQLite, SQL | [`etap5_sql.ipynb`](etap5_sql.ipynb) | Relational schema, ERD, 13 queries |
| 6 | [Scikit-learn](stages/06-scikit-learn/README.md) | scikit-learn | [`etap6_Zaawansowana_analiza.ipynb`](etap6_Zaawansowana_analiza.ipynb) | Regression, classification, GridSearchCV |
| 7 | [Big Data](stages/07-big-data/README.md) | pandas, Dask, PySpark, Parquet | [`etap7_Big_data.ipynb`](etap7_Big_data.ipynb) | Memory optimization, chunking, format comparison |

## Key findings

- **Age and occupation matter.** Deposit uptake follows a U-shaped pattern across age groups: 42.1% for clients aged 65+, 25.6% for ages 18–24, and about 9–10% for ages 35–54. Students (28.7%) and retirees (22.8%) convert best.
- **Campaign effectiveness by month.** March had the highest conversion rate (52.0%), but only 477 calls were made that month. May had the most calls (13,766) and a conversion rate of only 6.7%.
- **More contacts do not help.** Conversion falls from 14.6% for one contact to 4.2% for ten or more.
- **Predicting the decision is moderately hard.** The best tuned model (random forest) reached an F1-score of 0.51 on the test set. Its accuracy of about 90% mostly reflects the majority class.
- **Predicting account balance is hard.** Linear regression explains only about 4.7% of the variance (R² = 0.047).
- **Efficient storage.** Converting column types cut memory usage by 93.6%, and Parquet files were about 12 times smaller than CSV.

## Repository layout

```
bank-marketing-analysis/
├── README.md
├── czyszczenie_danych.py             # Stage 2: cleaning script
├── etap3_analiza_danych.ipynb        # Stage 3
├── etap4_wizualizacja.ipynb          # Stage 4
├── etap5_sql.ipynb                   # Stage 5
├── etap6_Zaawansowana_analiza.ipynb  # Stage 6
├── etap7_Big_data.ipynb              # Stage 7
└── stages/                           # one README per stage
    ├── 01-dataset/
    ├── 02-data-preparation/
    ├── 03-pandas-numpy/
    ├── 04-visualization/
    ├── 05-sql/
    ├── 06-scikit-learn/
    └── 07-big-data/
```

The data file `bank-full.csv` is not included. Download it from the UCI link above and place it in the same folder as the code. Stages 2–7 create their own output files (`bank-full_clean.csv`, `bank.db`, `bank_big.csv`), which are not stored in the repository.

## How to run

Requirements: Python 3.10+ and the following packages:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn dask pyspark pyarrow
```

Suggested run order (based on the report): run `czyszczenie_danych.py` first to create `bank-full_clean.csv`, then the notebooks in order from stage 3 to stage 7. Stage 7 creates a file of about 79 MB, so it should not be committed to the repository.

PySpark requires Java to be installed. Load the data with the correct separator:

```python
import pandas as pd
df = pd.read_csv("data/bank-full.csv", sep=";")
```

## Known issues

- **Stage 5 row counts are inflated.** The `Kontakty` table reports 3,008,287 rows and a total call duration of 764,560,569 seconds. The dataset has 45,211 records, and the total call duration is about 11.7 million seconds. The likely cause is duplicated rows created by the join in the `INSERT ... SELECT` step. This needs to be fixed before the SQL results (queries 6, 8, 10–13) are used as final.
- **Stage 6 uses `duration` as a feature.** The call duration is known only after the call ends, so it cannot be used to predict the decision in advance. The models are a demonstration of the workflow, not a deployable prediction tool.
- **Stage 7 is a simulated big-data test.** The input was copied 22 times, so the statistics stay the same. The timings depend on the hardware, Spark ran locally, and the Parquet write failed with a `PermissionError` on the author's machine.

## Data source and citation

Moro, S., Cortez, P., & Rita, P. (2014). *A data-driven approach to predict the success of bank telemarketing.* Decision Support Systems, 62, 22–31.
