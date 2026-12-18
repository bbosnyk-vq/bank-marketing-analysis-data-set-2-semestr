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

| # | Stage | Main tools | Outcome |
|---|---|---|---|
| 1 | [Dataset](stages/01-dataset/README.md) | pandas | Dataset description, variables, research questions |
| 2 | [Data preparation](stages/02-data-preparation/README.md) | pandas | Quality checks, cleaned file |
| 3 | [Pandas and NumPy analysis](stages/03-pandas-numpy/README.md) | pandas, NumPy | Filtering, grouping, statistics, correlations |
| 4 | [Visualization](stages/04-visualization/README.md) | Matplotlib, Seaborn | Seven charts with interpretation |
| 5 | [SQL](stages/05-sql/README.md) | SQLite, SQL | Relational schema, ERD, 13 queries |
| 6 | [Scikit-learn](stages/06-scikit-learn/README.md) | scikit-learn | Regression, classification, GridSearchCV |
| 7 | [Big Data](stages/07-big-data/README.md) | pandas, Dask, PySpark, Parquet | Memory optimization, chunking, format comparison |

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
├── data/              # place bank-full.csv here (download from UCI)
├── stages/            # one README per stage
│   ├── 01-dataset/
│   ├── 02-data-preparation/
│   ├── 03-pandas-numpy/
│   ├── 04-visualization/
│   ├── 05-sql/
│   ├── 06-scikit-learn/
│   └── 07-big-data/
├── notebooks/         # Jupyter / Colab notebooks for each stage
└── README.md
```

## How to run

Requirements: Python 3.10+ and the following packages:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn dask pyspark pyarrow
```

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
