The project idea is to get the averige salary data from Swedish Statistics buro for all the commune in Sweden together with the tax rate in the commune and then find the "best" commune  - highest medium salary + lowers commune taxes



\## The model



\* \*\*Kind of problem:\*\* Regression, because the target is a continuous numerical value (each municipality's `Annual Median Net Income (SEK)` or a combined financial score) rather than a discrete category.

\* \*\*Metric:\*\* MAE (Mean Absolute Error), because it measures the average prediction error in the exact same unit as the target (SEK/year), making it easy to interpret how far off the model's estimates are.

\* \*\*Baseline:\*\* Always predicting the median `Annual Median Net Income (SEK)` across all municipalities 





\* \*\*Kind of problem:\*\* Classification, because the target is a binary category (`Recommended`: 1 for top-performing municipalities above the median net income, 0 otherwise) rather than a continuous number.

\* \*\*Metric:\*\* F1-score, because it balances precision and recall so the model neither misses genuinely good municipalities nor falsely recommends weaker ones.

\* \*\*Baseline:\*\* A majority-class dummy classifier that always predicts the most common label in the dataset.





\* \*\*Kind of problem:\*\* Regression, because the target is a continuous normalized score (`Total Score` from 0 to 1) combining municipal tax rate, median salary, and net income.

\* \*\*Metric:\*\* RMSE (Root Mean Squared Error), because it penalizes large ranking mistakes more heavily than small ones while staying on the same 0–1 scale as the score.

\* \*\*Baseline:\*\* Always predicting the mean `Total Score` across all municipalities in the dataset.



## The comparison

| Model | Mean <metric and unit, if any> in cross-validation |
|---|---|
| Baseline: <the simplest guess> | <number> |
| <model 1> | <number> |
| <model 2> | <number> |

The best model is <name>, with <the settings you chose, or the defaults>.
On the test data I measured <metrics and results from the same predictions>.