# Stage 7 – Big Data: Processing and Optimizing Large Datasets

[← Back to project overview](../../README.md)

**Code:** [`etap7_Big_data.ipynb`](../../etap7_Big_data.ipynb)

## Goal

Learn practical ways to work with larger datasets: reducing memory use, speeding up computations, processing data in chunks, using Dask and PySpark, and choosing an efficient file format.

## Setup

The cleaned dataset was copied 22 times with `pd.concat`, producing `bank_big.csv`.

| Parameter | Value |
|---|---|
| Original dataset | 45,211 × 17, ≈25.75 MB in memory |
| Expanded dataset | 994,642 × 17 |
| File size (`bank_big.csv`) | 78.70 MB |
| Generation and save time | 3.31 s |

Because the data is duplicated, the statistics stay the same as in the original dataset. This makes the test useful for measuring performance, but not for measuring real big-data behavior.

## Task 1 – Creating the large dataset

Built the expanded file with `pd.concat([df] * 22, ignore_index=True)` and saved it with `to_csv(sep=";")`. The average age is 40.94, average balance 1,362.27, and average call duration 258.16 seconds. The maximum call duration is 4,918 seconds.

## Task 2 – Reducing memory use

Measured memory with `memory_usage(deep=True)` and changed the types: `int64` → `int32`, `float64` → `float32`, and `object` → `category`.

| Measure | Value |
|---|---|
| Before | 566.47 MB |
| After | 36.05 MB |
| Saved | 530.42 MB (**93.64%**) |

Converting text columns to `category` gave the largest saving, because repeated values are stored as codes. Downcasting numeric types should only be done after checking the value ranges.

## Task 3 – Chunked processing

Read the file with `pd.read_csv(..., chunksize=100_000)`, which produces 10 chunks. For each chunk, computed the sum of `balance`, the sum of `duration`, and the sum of `balance` per `job`, then combined the partial results.

| Result | Value |
|---|---|
| Total balance | 1,354,973,004 |
| Total call duration | 256,779,842 s |
| Time, chunked | 1.859 s |
| Time, whole file | 1.415 s |

Chunking was slightly slower here. Its main benefit is that only one chunk is in memory at a time, which matters when a file is larger than RAM. Partial results can be combined for sums, but not for exact medians.

## Task 4 – Loops vs. `apply()` vs. vectorized operations

Computed `duration / campaign` for 50,000 rows in three ways, and checked the results with `np.allclose()`.

| Method | Time | Speedup vs. loop |
|---|---|---|
| `for` loop with `iterrows()` | 1.418 s | 1× |
| `apply()` with `lambda` | 0.250 s | 5.67× |
| Vectorized operation | 0.00625 s | 227× |

Avoid iterating over rows in pandas whenever the same operation can be written on whole columns.

## Task 5 – Dask

Read the file with `dask.dataframe`, then computed the mean balance, the sum of balance per job, and related aggregations. Dask created only one partition, so it could not use parallel processing.

| Measure | Dask | pandas |
|---|---|---|
| Partitions | 1 | – |
| Mean balance | 1,362.27 | 1,362.27 |
| Time | 12.464 s | 0.126 s |

Results matched. Dask adds scheduling overhead, so it is most useful for large datasets split into many partitions.

## Task 6 – PySpark

Started a local Spark session (`master='local[*]'`), read `bank_big.csv` with schema inference, filtered clients with balance above 1,000, and grouped them by job.

| Job | Clients | Total balance | Avg. call (s) |
|---|---|---|---|
| management | 78,980 | 335,842,276 | 271.18 |
| blue-collar | 61,182 | 196,979,882 | 269.69 |
| technician | 51,062 | 183,042,750 | 268.21 |

Retirees had the longest average call (310.49 s) among the groups shown. The aggregation ran correctly, but saving the result to Parquet failed with a `PermissionError` on the author's machine, so the saved file was not verified. The session ran on one computer, so this was not a cluster test.

## Task 7 – Comparing file formats

Compared CSV, JSON, and Parquet on the optimized dataframe.

| Format | Size (MB) | Write (s) | Read (s) |
|---|---|---|---|
| CSV | 78.703 | 2.883 | 1.557 |
| JSON | 241.856 | 2.826 | 16.180 |
| Parquet | **6.597** | **0.849** | **0.937** |

Parquet was about 12 times smaller than CSV and about 37 times smaller than JSON. It was also the fastest to write and read. JSON is readable and easy to exchange, but it was the least efficient here.

## Answers on scaling

- **Does the dataset fit in memory?** Yes. The expanded dataset takes 566 MB before optimization and 36 MB after.
- **What happens at 10× or 100× the size?** Memory grows linearly. Extrapolating the measurements, the unoptimized data would need about 5.5 GB at 10× and about 55 GB at 100×, while the optimized data would need about 360 MB and 3.5 GB. These are estimates, not measurements.
- **How can memory use be reduced?** Change column types, read only the needed columns (`usecols`), process data in chunks, use a columnar format such as Parquet, or use distributed tools such as Dask or Spark.
- **Which tool should be used?** For about one million rows, pandas with optimized types is the best choice. Dask or Spark become worthwhile when data exceeds RAM or can be split across many partitions or cluster nodes. Polars was not tested in this project.

## Conclusions

Efficiency depends on how data is stored, how many partitions it has, how much memory is available, and the type of operation. Type optimization and vectorized operations gave the largest immediate gains. Dask and Spark are built for scaling, but they need a suitable environment to show their advantage.

## Limitations

- All timings depend on the hardware and the current system load.
- The dataset is duplicated, so it does not reflect real big-data complexity.
- Dask used a single partition, and Spark ran in local mode.
- The Parquet write from PySpark failed on the author's machine, so the Spark output file was not confirmed.
