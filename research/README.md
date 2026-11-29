# Research companion notebooks

These are newly reconstructed reference benchmarks, not the original experiments or exact replications. Both default to synthetic data for a smoke test. No bank, customer, or competition data are redistributed. For real-data runs accept the dataset terms, attach data in Kaggle, set DEMO=False, and follow the explicit schema and feature availability requirements. Never claim the synthetic results reproduce the papers.

| Notebook | Related publication | Scope |
|---|---|---|
| [Loan risk](loan-risk/loan-risk.ipynb) | [ACM DOI](https://doi.org/10.1145/3729706.3729742) | train-only feature filtering, LightGBM, CatBoost, SHAP, equal-weight fusion |
| [Card fraud](card-fraud/card-fraud.ipynb) | [EWA DOI](https://doi.org/10.54254/2755-2721/2025.AST27335) | chronological benchmark, class weighting, validation threshold, optional feature-token hybrid |

Install the packages in requirements.txt (Python 3.11 recommended). In Kaggle, import the ipynb file, add permitted data, and Run All. Original model code and exact samples have not been supplied. The real-data results and exact reproduction are not verified. Report AP separately from ROC-AUC, minority-class metrics and test prevalence. Cite software and original papers according to actual reuse. Apache-2.0 applies to the repository code, not third-party data or publisher PDFs.
