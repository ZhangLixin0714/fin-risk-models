# Home Credit Consumer Loan Risk — Reconstructed Reference Benchmark

**Status:** Public research companion benchmark (not an exact reproduction).

## Related publication

Lixin Zhang (2025), “Using Explainable Machine Learning to Predict Loan Risk in Consumer Finance,” CSAIDE ’25, pp. 235–238. [DOI: 10.1145/3729706.3729742](https://doi.org/10.1145/3729706.3729742). The paper and this notebook are distinct works. The notebook does not reproduce the paper’s original sample, processing, split, or fitted models.

## Data and design

The successful Kaggle saved run inspected for this release is [Version 1](https://www.kaggle.com/code/zhanglixin0714/explainable-credit-risk-lgbm-catboost-shap), dated November 29, 2026. It used the Home Credit Credit Risk Model Stability competition data (Kaggle competition; competition data terms apply; the data are not redistributed here). The run reports 1,526,659 base decision rows and 47,994 target-positive observations. It joined case-level depth-0 tables and used a chronological decision-date partition: training 2019-01-01 to 2020-01-21, validation 2020-01-22 to 2020-05-29, and test 2020-05-30 to 2020-10-05. Model fitting was capped at 120,000 training rows; validation and test were not subsampled.

The saved test results report:

| Model | ROC-AUC | Average Precision |
|---|---:|---:|
| Logistic regression | 0.768446 | 0.078322 |
| LightGBM | 0.785295 | 0.101671 |
| CatBoost | 0.735789 | 0.083750 |
| Equal-weight LightGBM/CatBoost | 0.776668 | 0.098564 |

These are results displayed in the Kaggle saved run, not independently reproduced in a separate environment. The public GitHub notebook is the project companion; exact byte-level identity with the executed Kaggle snapshot has not been verified.

## Reproduce

1. Review and accept the [Kaggle competition rules/data terms](https://www.kaggle.com/competitions/home-credit-credit-risk-model-stability/data).
2. Import [loan-risk.ipynb](loan-risk.ipynb) into Kaggle or prepare the competition files in the expected input directory.
3. Use the notebook’s documented real-data switch and run all cells. Its default synthetic demo is only a smoke test.
4. Retain the runtime, package versions, notebook version, and output logs with any new run.

Dependencies are listed in [research/requirements.txt](../requirements.txt). Do not redistribute competition files.

## Limitations

This is a reconstructed reference benchmark, not the original paper experiment or exact reproduction. It uses one chronological split, selected case-level depth-0 fields, training-only filtering/imputation, and a capped training fit. The challenge’s held-out test population is not used. Feature-level availability still requires review against definitions and operational procedures. ROC-AUC and AP depend on population and prevalence; the result does not establish deployment performance or bank control effectiveness.

## Citation

- For the published paper: Zhang, L. (2025). *Using Explainable Machine Learning to Predict Loan Risk in Consumer Finance*. https://doi.org/10.1145/3729706.3729742
- For code reuse: see [CITATION.cff](CITATION.cff), cite this repository/notebook as the implementation, and include the Kaggle URL and run version where relevant.
