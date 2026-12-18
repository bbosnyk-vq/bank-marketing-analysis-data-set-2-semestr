# Stage 3 – Data Analysis with Pandas and NumPy

[← Back to project overview](../../README.md)

**Code:** [`etap3_analiza_danych.ipynb`](../../etap3_analiza_danych.ipynb)

## Goal

Practice the core Pandas and NumPy operations on the cleaned dataset: loading, filtering, sorting, aggregation, grouping, descriptive statistics, correlation, and array operations.

## Tasks and results

**Task 0 – Loading.** Loaded the file with `pd.read_csv(sep=";")` and added the helper column `y_num` (1 = deposit opened, 0 = not). The dataset has 45,211 rows and 17 original columns.

**Task 1 – Filtering with `.loc`.** Four filters were applied, two of them compound:

| Condition | Clients |
|---|---|
| `balance > 5000` | 2,845 |
| `job == "student"` | 938 |
| `age >= 60` and `y == "yes"` | 600 |
| `job == "management"` and age between 25 and 30 | 1,164 |

**Task 2 – Sorting.** Sorted by `age` (descending), then by `education` (ascending) and `balance` (descending). The highest balance in the `primary` education group is 71,188.

**Task 3 – Aggregation on `balance`.**

| Measure | Value |
|---|---|
| Mean | 1,362.27 |
| Median | 448 |
| Minimum | −8,019 |
| Maximum | 102,127 |
| Sum | 61,589,682 |

The mean is more than three times the median because a few very large balances pull the average up.

**Task 4 – Grouping with `groupby`.** Grouped by `job`:
- Highest average balance: retired (≈1,984). Lowest: services (≈997).
- Highest share of deposits (`agg()` result): students 28.7%, retired 22.8%. Lowest: blue-collar 7.3%.

**Task 5 – Descriptive statistics.** Age ranges from 18 to 95 (mean 40.9, median 39). Balance has a standard deviation of 3,044.77 and a variance of about 9.27 million, which points to wide spread and outliers. Only about 11.7% of clients opened a deposit.

**Task 6 – Correlation (Pearson).**

| Pair | Correlation |
|---|---|
| `pdays` – `previous` | 0.455 |
| `duration` – `y_num` | 0.395 |
| `age` – `balance` | 0.098 |
| `duration` – `campaign` | −0.085 |

Longer calls are more often followed by a deposit. Correlation does not show causation.

**Task 7 – NumPy operations.** Converted `balance` to an array and computed the mean, median, population standard deviation (3,044.73), and 75th percentile (1,428). `np.where` created the column `Poziom_balance` (`High` for balance > 500): 21,546 clients high, 23,665 low. Also computed the z-score of balance and `np.corrcoef` between `duration` and `y_num` (0.395), which matches the Pandas result.

## Conclusions

Pandas and NumPy make it easy to filter, group, and summarize the data. The averages and sums are strongly affected by outliers, so medians and per-group rates are better for comparisons.
