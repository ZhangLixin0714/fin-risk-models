# FinRiskLab Research Index

This index distinguishes published papers, companion code, regulatory research, and planned directions. A related paper and a benchmark implementation are separate objects; the benchmark notebooks are reconstructed reference implementations, not exact reproductions.

## Published research and companion benchmarks

### Explainable consumer credit risk

- **Research title:** *Using Explainable Machine Learning to Predict Loan Risk in Consumer Finance*
- **Research area:** Explainable AI; consumer credit risk.
- **Publication:** 2025 conference paper, CSAIDE ’25, pp. 235–238.
- **Status:** Peer-reviewed publication; companion benchmark publicly released.
- **Paper:** [DOI 10.1145/3729706.3729742](https://doi.org/10.1145/3729706.3729742) · [FinRiskLab paper page](https://finrisklab.dev/publications/explainable-loan-risk-2025.html)
- **Code:** [Notebook](loan-risk/loan-risk.ipynb) · [Project guide](loan-risk/README.md) · [Kaggle saved run](https://www.kaggle.com/code/zhanglixin0714/explainable-credit-risk-lgbm-catboost-shap)
- **Data:** Home Credit Credit Risk Model Stability competition data are attached through Kaggle and are not redistributed. Data terms apply.
- **Reproducibility:** Kaggle shows a successful saved Version 1 run dated November 29, 2026. The public GitHub notebook is the companion source; byte-for-byte identity to Kaggle’s executed snapshot has not been independently established.
- **Citation:** Cite the DOI for paper claims; cite the notebook/repository if reusing the benchmark code.
- **Limitations:** Reconstructed benchmark, not exact paper reproduction; temporal split and selected depth-0 case-level fields; Kaggle runtime/package versions can affect results. See [project guide](loan-risk/README.md).

### Credit-card fraud detection

- **Research title:** *Credit Card Fraud Detection Based on Machine Learning Algorithms*
- **Research area:** Fraud analytics; imbalanced classification.
- **Publication:** 2025, *Applied and Computational Engineering*, 197, 34–41.
- **Status:** Peer-reviewed publication; companion benchmark publicly released.
- **Paper:** [DOI 10.54254/2755-2721/2025.AST27335](https://doi.org/10.54254/2755-2721/2025.AST27335) · [FinRiskLab paper page](https://finrisklab.dev/publications/credit-card-fraud-2025.html)
- **Code:** [Notebook](card-fraud/card-fraud.ipynb) · [Project guide](card-fraud/README.md) · [Kaggle saved run](https://www.kaggle.com/code/zhanglixin0714/credit-card-fraud-leakage-aware-benchmark)
- **Data:** Kaggle ULB Credit Card Fraud Detection dataset (mlg-ulb/creditcardfraud), 284,807 rows and 492 fraud records in the inspected run; not redistributed.
- **Reproducibility:** Kaggle shows a successful saved Version 1 run dated November 29, 2026. The public GitHub notebook is the companion source; byte-for-byte identity to Kaggle’s executed snapshot has not been independently established.
- **Citation:** Cite the DOI for paper claims; cite the notebook/repository if reusing the benchmark code.
- **Limitations:** Reconstructed benchmark, not exact paper reproduction; chronological split within this dataset, no customer-disjoint key; engineered PCA variables restrict interpretation. See [project guide](card-fraud/README.md).

## Regulatory research and public comments

### FinCEN Customer Due Diligence

- **Title:** *Risk-Based Customer Due Diligence: Maintaining Control Effectiveness While Reducing Redundant Verification*
- **Status:** Independent public comment submitted December 2, 2026; public docket record **FINCEN-2026-0298-0023**.
- **Official record:** [Regulations.gov comment](https://www.regulations.gov/comment/FINCEN-2026-0298-0023) · Docket FINCEN-2026-0298 · RIN 1506-AB78.
- **Release:** [fincen-cdd-2026-v1.0.0](https://github.com/ZhangLixin0714/fin-risk-models/releases/tag/fincen-cdd-2026-v1.0.0) · [Research package ZIP](https://github.com/ZhangLixin0714/fin-risk-models/releases/download/fincen-cdd-2026-v1.0.0/FinRiskLab_FinCEN_Public_Research_v1.0.0.zip).
- **Documents:** [Public comment PDF](fincen-cdd-2026/documents/FinRiskLab_FinCEN_Public_Comment_Submission.pdf) · [Technical appendix PDF](fincen-cdd-2026/documents/FinRiskLab_FinCEN_Technical_Appendix_Submission.pdf) · [project guide](fincen-cdd-2026/README.md).
- **Reproducibility:** The released package includes 25 scripted synthetic control scenarios and cost sensitivity materials. Passing synthetic tests verifies pre-specified logic only; cost scenarios are not measured bank costs.
- **Citation:** Cite the official docket record and relevant attachment when discussing the comment; cite the software CFF only when reusing software.
- **Limitations:** PSC is a 1,000-record convenience sample; SEC filings are not bank CDD labels; GLEIF accounting-consolidation relationships are not natural-person beneficial ownership; five institutions/six actions do not estimate industry incidence. Public listing is not agency endorsement or adoption.

## Model library

The repository root retains the dated financial risk monitoring model library. See [Available Models](../README.md#risk-monitoring-model-library).

## Planned research directions

These are planned, not completed public research releases:

1. Accounting-Aware Fund-Flow Graph / Graph-Based Financial Auditing
2. SEC AAER and XBRL Financial Misconduct Benchmark
3. Regulatory Enforcement Analytics

No confidential bank audit material, customer data, transaction data, internal SQL, or private evidence matrix is included.

## Reproducibility and citation

Install dependencies from [requirements.txt](requirements.txt). Each project guide lists its execution path, permitted data requirements, and limitations. Check the relevant project CITATION.cff for software citation. Cite a paper DOI only when referring to the paper’s own research.

See [Research Release Guidelines](RESEARCH_RELEASE_GUIDELINES.md) for status definitions and release practices.
