# Stage 1 – Dataset

[← Back to project overview](../../README.md)

**Code:** no separate file. This stage is documented here.

## Goal

Understand the data, define the analysis goal, and formulate research questions.

## Source

UCI Machine Learning Repository, *Bank Marketing* dataset: [archive.ics.uci.edu/dataset/222](https://archive.ics.uci.edu/dataset/222/bank+marketing). The file used is `bank-full.csv` (separator `;`).

## Dataset overview

- **Records:** 45,211
- **Columns:** 17 (18 after adding the helper column `y_num` in Stage 3)
- **Unit of observation:** one client contacted about a term deposit

| Group | Variables |
|---|---|
| Client profile | `age`, `job`, `marital`, `education` |
| Finances | `balance`, `default`, `housing`, `loan` |
| Campaign contact | `contact`, `day`, `month`, `duration`, `campaign`, `pdays`, `previous`, `poutcome` |
| Target | `y` (yes / no) |

Notes on selected variables:

- `balance` is the average yearly balance in euros (negative values mean overdraft).
- `duration` is the length of the last call in seconds.
- `campaign` is the number of contacts with the client during this campaign.
- `pdays` is the number of days since the client was last contacted in a previous campaign. The value `-1` means there was no previous contact.

## Analysis goal

Find which client characteristics influence the effectiveness of a telemarketing campaign, and build a model that predicts whether a client will accept the offer.

## Research questions

1. How do age and job affect the decision to open a deposit?
2. In which months was the campaign most effective?
3. Does the number of contacts with a client increase the chance of acceptance?

## Points to keep in mind

- The target `y` is imbalanced: only about 11.7% of clients said yes.
- `duration` is known only after the call ends, so it should not be used to predict the outcome in advance.
