# Credit Card Fraud — Leakage-Aware Reconstructed Reference Benchmark

**Status:** Public research companion benchmark (not an exact reproduction).

## Related publication

Lixin Zhang (2025), “Credit Card Fraud Detection Based on Machine Learning Algorithms,” *Applied and Computational Engineering*, 197, 34–41. [DOI: 10.54254/2755-2721/2025.AST27335](https://doi.org/10.54254/2755-2721/2025.AST27335). The published paper and this notebook are separate works; this notebook does not recreate the paper’s original data processing or model.

## Data, run, and metrics

The successful Kaggle [Version 1 saved run](https://www.kaggle.com/code/zhanglixin0714/credit-card-fraud-leakage-aware-benchmark) was dated November 29, 2026 and used Kaggle’s ULB Credit Card Fraud Detection dataset (mlg-ulb/creditcardfraud), creditcard.csv. The run reports 284,807 transactions and 492 fraud cases (0.1727%). It uses a chronological split by Time:

| Partition | Rows | Fraud | Prevalence |
|---|---:|---:|---:|
| Train | 162,992 | 356 | 0.2184% |
| Validation | 61,675 | 59 | 0.0957% |
| Test | 60,140 | 77 | 0.1280% |

Saved test results:

| Model | ROC-AUC | Average Precision |
|---|---:|---:|
| Logistic regression | 0.982456 | 0.751009 |
| Random Forest | 0.974174 | 0.809326 |
| LightGBM | 0.981060 | 0.800575 |
| CatBoost | 0.945518 | 0.739580 |
| LSTM–Transformer + KELM-style prototype | 0.885551 | 0.482146 |

These metrics are transcribed from the saved Kaggle run; they have not been independently reproduced outside Kaggle. The GitHub notebook is a companion source, but exact byte-level identity to the executed snapshot has not been verified. The hybrid is an illustrative feature-token prototype, not an actual transaction sequence or exact reconstruction of the paper model.

## Reproduce

1. Review the Kaggle dataset terms at https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud.
2. Import [card-fraud.ipynb](card-fraud.ipynb) into Kaggle, add the dataset, and run all cells.
3. The notebook’s default synthetic mode is a smoke test. Use its documented real-data setting only with the permitted dataset.
4. Preserve run version, package/runtime information, and output logs.

Dependencies are listed in [research/requirements.txt](../requirements.txt). The dataset is not redistributed.

## Limitations

This is a reconstructed benchmark, not an exact reproduction of the paper. It uses one chronological split of the canonical public file. No customer-disjoint identifier is available; PCA-derived variables constrain interpretation. Chronological separation within this historical file does not prove future-market robustness or production efficacy. The hybrid kernel score is not calibrated. ROC-AUC should be read alongside Average Precision and the test prevalence.

## Citation

- For the published paper: Zhang, L. (2025). *Credit Card Fraud Detection Based on Machine Learning Algorithms*. https://doi.org/10.54254/2755-2721/2025.AST27335
- For code reuse: see [CITATION.cff](CITATION.cff), cite the repository/notebook as the implementation, and include the Kaggle URL and run version where relevant.
