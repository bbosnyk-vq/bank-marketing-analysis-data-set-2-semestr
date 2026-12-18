# Stage 6 – Scikit-learn: Regression, Classification, and Optimization

[← Back to project overview](../../README.md)

**Code:** [`etap6_Zaawansowana_analiza.ipynb`](../../etap6_Zaawansowana_analiza.ipynb)

## Goal

Prepare real data for modeling, build regression and classification models, evaluate them, optimize one model with cross-validation and `GridSearchCV`, and use the final model to predict new cases.

## Setup

- **Data:** `bank-full_clean.csv` (45,211 rows, 17 columns)
- **Split:** 80% training, 20% test. Classification uses `stratify=y` to keep the class ratio.
- **Preprocessing:** `Pipeline` with `SimpleImputer` (median for numeric, most frequent for categorical), `OneHotEncoder` for text columns, and `StandardScaler` for logistic regression and KNN.
- **Libraries:** pandas, NumPy, Matplotlib, Seaborn, scikit-learn

Pipelines fit preprocessing only on the training data, which prevents data leakage from the test set.

## Task 1 – Data check

No missing values or duplicates. Numeric and categorical features were prepared for modeling. A correlation matrix showed weak linear relationships between most features. The strongest was `pdays`–`previous` (≈0.45).

## Task 2 – Linear regression (target: `balance`)

`balance` was the target. The features were all other columns except `y` and `balance`. Test set: 9,043 records.

| Metric | Value |
|---|---|
| MAE | 1,486.86 |
| MSE | 9,338,627.31 |
| RMSE | 3,055.92 |
| R² | 0.047 |

An R² of 0.047 means the model explains only about 4.7% of the variation in balance.

## Task 3 – Comparing regression models

All models used the same split, and RMSE was the main criterion.

| Model | MAE | MSE | RMSE | R² |
|---|---|---|---|---|
| Linear regression | 1,486.86 | 9,338,627 | 3,055.92 | 0.047 |
| Random forest | 1,634.06 | 10,384,090 | 3,222.44 | −0.060 |
| Decision tree | 2,040.39 | 20,282,100 | 4,503.57 | −1.070 |

Linear regression was the best of the three. Its R² is still low, and a negative R² means a model does worse than simply predicting the mean.

## Task 4 – Classification (target: `y`)

Models: logistic regression, KNN, decision tree, and random forest. The target was encoded as yes = 1, no = 0.

| Model | Accuracy | Precision | Recall | F1-score |
|---|---|---|---|---|
| Logistic regression | 0.9012 | 0.6445 | 0.3478 | 0.4518 |
| KNN | 0.8962 | 0.5990 | 0.3403 | 0.4340 |
| Decision tree | 0.8746 | 0.4649 | 0.4754 | 0.4701 |
| Random forest | **0.9043** | **0.6491** | 0.3970 | **0.4927** |

**Confusion matrices** (TN, FP, FN, TP):

| Model | TN | FP | FN | TP |
|---|---|---|---|---|
| Logistic regression | 7,782 | 203 | 690 | 368 |
| KNN | 7,744 | 241 | 698 | 360 |
| Decision tree | 7,406 | 579 | 555 | 503 |
| Random forest | 7,758 | 227 | 638 | 420 |

Random forest had the best accuracy, precision, and F1-score. The decision tree had the highest recall (0.4754) but more false alarms. Accuracy alone is not enough here because the classes are imbalanced.

## Task 5 – Cross-validation and optimization

Random forest was chosen for tuning.

- **Before tuning:** 5-fold `StratifiedKFold` with F1 gave a mean of 0.4914 (standard deviation 0.0212).
- **Grid searched with `GridSearchCV`:** `n_estimators` ∈ {50, 100}, `max_depth` ∈ {10, 20, None}, `min_samples_split` ∈ {2, 5}.
- **Best parameters:** `max_depth=None`, `min_samples_split=5`, `n_estimators=50`.
- **After tuning:** cross-validated F1 of 0.4961.

| Test set | Accuracy | Precision | Recall | F1-score |
|---|---|---|---|---|
| Random forest, before tuning | 0.9043 | 0.6491 | 0.3970 | 0.4927 |
| Random forest, after tuning | 0.9069 | 0.6631 | 0.4149 | 0.5105 |

The gain is real but modest, so tuning should not be treated as a guarantee of high performance.

## Task 6 – Predicting new cases

A function `przewidz_depozyt(klient_dict)` takes a dictionary with one client's data and returns the predicted class (`yes`/`no`) and the probability of `yes` in percent. It was tested on five profiles:

| Client | Age | Job | Balance | Duration (s) | Prediction | P(yes) |
|---|---|---|---|---|---|---|
| 1 | 58 | retired | 5,000 | 600 | yes | 90.9% |
| 2 | 32 | blue-collar | 100 | 80 | no | 0.0% |
| 3 | 45 | management | 12,000 | 420 | no | 44.0% |
| 4 | 24 | student | 800 | 500 | yes | 79.1% |
| 5 | 40 | technician | −200 | 120 | no | 2.7% |

Client 3 is close to the decision threshold. The probability is the model's estimate based on the features, not a guarantee of what the client will do.

## Conclusions

- Predicting account balance from these features is hard (R² = 0.047).
- For deposit classification, accuracy is misleading because of class imbalance. F1-scores are about 0.43–0.51.
- Random forest performed best, and tuning added a modest gain.
- The workflow covers the full cycle: preparation, training, evaluation, tuning, and prediction.

## Limitations

- **`duration` leaks the outcome.** It is only known after the call, so using it in a real prediction system is not possible. Removing it would give a more realistic model and most likely lower scores.
- The default decision threshold of 0.5 misses many buyers (recall ≈ 0.35–0.48). Adjusting the threshold to the business goal could help.
- Results come from one train/test split. Repeating the experiment with different random seeds would show how stable the scores are.
