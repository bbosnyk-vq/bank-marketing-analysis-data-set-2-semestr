# Stage 2 – Data Preparation

[← Back to project overview](../../README.md)

**Code:** [`czyszczenie_danych.py`](../../czyszczenie_danych.py)

## Goal

Check the quality of the dataset and clean it so it can be used for analysis and modeling.

## Checks and operations

| Check | Method | Result |
|---|---|---|
| Missing values | `isnull().sum()` | 0 in every column, so no imputation or row removal was needed |
| Duplicates | `duplicated().sum()`, `drop_duplicates()` | 0 duplicates removed |
| Invalid values | range checks | None found. `age` is 18–95, `duration` is ≥ 0. Negative balances (3,766 rows, minimum −8,019) are overdrafts and were kept |
| Text consistency | category review | Categories are lowercase and consistent, so `replace()` was not needed |
| Data types | `astype` | 10 text columns converted to `category`, reducing memory use by about 89% (≈27 MB → ≈3 MB) |
| Outliers | IQR method on `balance` | 4,729 values (≈10.5%) flagged, with bounds −1,962 and 3,462. Kept, since they are real balances |

## "Unknown" values

The value `unknown` was kept as a separate category rather than removed:

| Column | Records with `unknown` |
|---|---|
| `job` | 288 |
| `education` | 1,857 |
| `contact` | 13,020 (≈28.8%) |
| `poutcome` | 36,959 (≈81.7%) |

## Output

The cleaned file is saved as `bank-full_clean.csv` (45,211 rows × 17 columns, separator `;`). The original file was not overwritten.

```python
df.to_csv("bank-full_clean.csv", index=False, sep=";")
```

## Before and after

| Parameter | Before | After |
|---|---|---|
| Records | 45,211 | 45,211 |
| Columns | 17 | 17 |
| Missing values | 0 | 0 |
| Duplicates | 0 | 0 |
| Memory usage | ≈27 MB | ≈3 MB |

## Observations for later stages

- `pdays = -1` is a code for "no previous contact" (about 81.7% of records). It is not a number of days, so it should not be treated as a regular number.
- `unknown` in `poutcome` and `contact` is a hidden form of missing data and needs to be handled deliberately.
- `duration` should not be used to predict the outcome, because it is only known after the call.
- The target is imbalanced (11.7% yes). Accuracy alone is misleading, so precision, recall, and F1-score should be reported as well.
- Outliers in `balance`, `duration`, and `campaign` are valid values. Medians or transformations are safer than deleting rows.
