# Stage 4 – Data Visualization

[← Back to project overview](../../README.md)

**Code:** [`etap4_wizualizacja.ipynb`](../../etap4_wizualizacja.ipynb)

## Goal

Create six required charts (plus one enlarged scatter plot) with Pandas, Matplotlib, and Seaborn, and interpret each one.

## Data preparation

- Loaded `bank-full_clean.csv`. No missing values were found.
- Added `y_num` (1 = deposit opened, 0 = not).
- Combined `day` and `month` into a `date` column. The dataset has no year, so 2026 was used as a placeholder.

## Charts

**1. Bar chart – total balance by job.** Management has the highest total (≈16.7 million), followed by blue-collar (≈10.5 million) and technician (≈9.5 million). Retirees have the highest average balance (≈1,984) but a small group (2,264 clients), so their total is about 4.5 million.
*Takeaway:* totals reflect group size, not wealth. Averages are better for comparing groups.

**2. Line chart – deposits by month.** Shows the number of clients who opened a deposit each month. May had the most (925), then August (688) and July (627). December (100) and January (142) had the fewest.
*Takeaway:* the counts follow the number of calls. March had the highest rate (52%), but only 477 calls were made that month. Rates are better for judging effectiveness.

**3. Pie chart – education structure.** Secondary 51.3%, tertiary 29.4%, primary 15.2%, unknown 4.1%. Together, secondary and tertiary make up 80.7% of clients.
*Takeaway:* the chart shows the composition of the dataset, not whether education affects decisions. That needs a separate comparison of conversion rates.

**4. Histogram – age distribution.** Ten bins of about 7.7 years each. The largest group is about 33–41 years (≈13,000 clients), followed by 25–33 years (≈11,700).
*Takeaway:* the distribution is right-skewed. About 55% of clients are between 25 and 41, and the count drops after age 50.

**5. Scatter plot – balance vs. call duration (full range).** Duration ranges from 0 to 4,918 seconds, and balance from −8,019 to 102,127. The Pearson correlation between `balance` and `duration` is 0.02.
*Takeaway:* there is no linear relationship. The highest balances appear with shorter calls.

**6. Scatter plot – zoomed to 0–2,000 seconds.** The area with the densest points is zoomed in so the structure is visible.
*Takeaway:* the spread is largest for shorter calls, and points cluster near zero for longer calls. No clear linear trend appears.

**7. Box plot – age by decision.** Medians are almost equal: about 39 years for `no` and 38 for `yes`. The `yes` group has a wider box (about 31–50 vs. 33–48) and a higher upper whisker (up to about 78 vs. 70).
*Takeaway:* the `yes` group includes more very young and very old clients, but age alone does not separate the groups well.

## Overall conclusions

The charts confirm the results from Stage 3. Clients are mostly 25–41 years old, balances are widely spread (mean 1,362 vs. median 448), and only about 11.7% of clients opened a deposit. Absolute counts (charts 1 and 2) can mislead, so rates and averages should be used for fair comparisons. Correlation does not imply causation, and these results come from a single dataset.
