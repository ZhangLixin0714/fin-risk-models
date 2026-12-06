# FinRiskLab — Open Research Repository for Financial Risk Analytics, Auditing and Regulatory Technology

An independent research repository connecting explainable machine learning, financial risk monitoring, graph-based auditing, and regulatory intelligence through transparent and evidence-based analytical methods.

## About FinRiskLab

FinRiskLab is the independent research work of Lixin Zhang, FRM. The repository brings together public research materials, reproducible companion benchmarks, regulatory research, and a practical risk-monitoring model library. It does not represent an employer, financial institution, regulator, or university.

Website: [finrisklab.dev](https://finrisklab.dev)

## Research Areas

- Explainable AI and consumer credit risk
- Financial risk analytics and fraud detection
- Graph-based financial auditing (research direction; no unpublished internal materials are included)
- Regulatory technology and evidence-based risk assessment

Research areas describe current interests. Completed public outputs are identified separately below.

## Research Publications and Companion Benchmarks

- **Using Explainable Machine Learning to Predict Loan Risk in Consumer Finance** (2025), DOI: [10.1145/3729706.3729742](https://doi.org/10.1145/3729706.3729742). [Paper record](https://finrisklab.dev/publications/explainable-loan-risk-2025.html) · [Reconstructed Home Credit benchmark](research/loan-risk/README.md) · [GitHub notebook](research/loan-risk/loan-risk.ipynb) · [Kaggle saved run](https://www.kaggle.com/code/zhanglixin0714/explainable-credit-risk-lgbm-catboost-shap).
- **Credit Card Fraud Detection Based on Machine Learning Algorithms** (2025), DOI: [10.54254/2755-2721/2025.AST27335](https://doi.org/10.54254/2755-2721/2025.AST27335). [Paper record](https://finrisklab.dev/publications/credit-card-fraud-2025.html) · [Reconstructed card-fraud benchmark](research/card-fraud/README.md) · [GitHub notebook](research/card-fraud/card-fraud.ipynb) · [Kaggle saved run](https://www.kaggle.com/code/zhanglixin0714/credit-card-fraud-leakage-aware-benchmark).

The Kaggle benchmarks are reconstructed reference implementations, not exact reproductions of the papers. They use separately described public data and evaluation designs; see the project notes for run dates, metrics, reproducibility scope, and limitations.

## Regulatory Research and Public Comments

**Risk-Based Customer Due Diligence: Maintaining Control Effectiveness While Reducing Redundant Verification** — independent technical public comment submitted to FinCEN on December 2, 2026, and publicly listed as Comment **FINCEN-2026-0298-0023**.

- Docket: [FINCEN-2026-0298](https://www.regulations.gov/docket/FINCEN-2026-0298/comments) · RIN 1506-AB78
- [Official public comment record](https://www.regulations.gov/comment/FINCEN-2026-0298-0023)
- [Research directory and evidence notes](research/fincen-cdd-2026/README.md)
- [Public Comment PDF](research/fincen-cdd-2026/documents/FinRiskLab_FinCEN_Public_Comment_Submission.pdf)
- [Technical Appendix PDF](research/fincen-cdd-2026/documents/FinRiskLab_FinCEN_Technical_Appendix_Submission.pdf)
- [Release v1.0.0](https://github.com/ZhangLixin0714/fin-risk-models/releases/tag/fincen-cdd-2026-v1.0.0) · [Versioned research package ZIP](https://github.com/ZhangLixin0714/fin-risk-models/releases/download/fincen-cdd-2026-v1.0.0/FinRiskLab_FinCEN_Public_Research_v1.0.0.zip)

Public docketing confirms receipt/public listing only. It does not imply FinCEN endorsement, adoption, or validation of the analysis.

## Risk Monitoring Model Library

The existing financial risk monitoring model library remains available below. The index currently contains 7426 model entries as of December 6, 2026. Model folders and links are retained in place.

## 📦 Available Models

| Date | Model Title | Description |
|------|-------------|-------------|
| 2025-07-29 | [Multiple Second-Hand-Mortgage Payouts to the Same Payee](./2025-07-29_multi-secondhand-mortgage/README.md) | Flags suspicious clusters where many borrowers share the same recipient account — a red flag for organised fraud. |
| 2025-09-05 | [Personal Loans — Concentrated Proceeds to a Single Counterparty (Branch-Level)](./2025-09-05_concentrated-loan-proceeds/README.md) | Detects cases where multiple personal loans are funneled into the same counterparty account within the same branch — useful for spotting fund-pooling, straw-buyer rings, or collusion. |
| 2025-09-06 | [Employee Self-Involvement in Own Loan Workflow](./2025-09-06_employee-self-involvement/README.md) | Flags loans where employees act on their own loan workflows — conflict-of-interest risk |
| 2025-09-07 | [Personal Business Loan — First-Year Delinquency After Origination](./2025-09-07_personal-business-loan-first-year-delinquency/README.md) | Flags personal business loans that become delinquent within the first year — key KPI for underwriting and channel risk. |
| 2025-09-11 | [Personal Loan — Quarter-End Origination & Early Next-Quarter Payoff](./2025-09-11_quarter-end-origination/README.md) | Flags quarter-end loans that are quickly repaid at the start of the next quarter — potential “window dressing” risk. |
| 2025-09-17 | [Mortgage — Large Card Installment in the 90 Days Pre-Disbursement](./2025-09-17_mortgage-pre-disbursement-card-installment/README.md) | Flags borrowers with sizable card-installments shortly before interest start — a signal of hidden liabilities or cash-flow stress. |
| 2025-09-26 | [Personal Loans — Overdue Post-Loan Task Backlog](./2025-09-26_overdue-post-loan-task-backlog/README.md) | Flags branches/officers with sustained backlogs of overdue post-loan tasks (weak controls, higher future risk). |
| 2025-10-15 | [Corporate Loans Used to Settle the Company’s Own Maturing Trade Bills](./2025-10-15_corp-loan-bill-redemption/README.md) | Matches loans within N days before a bill maturity (same company) where loan ≈ bill amount — signals liquidity recycling. |
| 2025-10-16 | [Corporate Trade Bill Issuance — Full-Portfolio Monitoring](./2025-10-16_corporate-bill-issuance/README.md) | Aggregates and flags abnormal corporate bill issuance versus loan exposure or historical trends. |
| 2025-10-17 | [SME Trade Bill Issuance — Monitoring Model](./2025-10-17_sme-bill-issuance/README.md) | Flags small & micro enterprises with abnormal bill issuance volume or ratios versus loan exposure. |
| 2025-11-02 | [Trade Bill Redemption — Advance Payment Detection](./2025-11-02_bill-redemption-advance/README.md) | Detects bills redeemed through third-party or bank advance payments prior to maturity, indicating potential hidden rollover risk. |
| 2025-11-14 | [Discount Financing — Artificial Green Classification (CRC Correction Category)](./2025-11-14_discount-green-classification-correction/README.md) | Detects enterprises whose green classification is inconsistent with financing behavior, especially discount flows contradicting green use-of-funds. |
| 2025-11-30 | [E-Collateral Quick Loan — Classified Assets (Substandard / Doubtful / Loss)](./2025-11-30_ecollateral-npl-classification/README.md) | Extracts and profiles NPL-classified E-Collateral Quick Loans for asset-quality monitoring. |
| 2025-12-12 | [Corporate Loan — Mortgage Contract Expiry Does Not Cover Loan Tenor](./2025-12-12_mortgage-expiry-gap/README.md) | Flags corporate loans where mortgage contracts expire before loan maturity, creating uncovered collateral risk. |
| 2025-12-24 | [Corporate Loan — Notes with Significant Provision Fluctuations](./2025-12-24_corporate-loan-provision-volatility/README.md) | Flags corporate loan notes with abnormal provisioning changes, supporting asset quality and accounting risk reviews. |
| 2026-01-25 | [SME Borrowers (Non-NPL) with External Fraud Events](./2026-01-25_sme-external-fraud-events-non-npl/README.md) | Identifies performing SME borrowers with external fraud, litigation, or dishonesty events as early warning signals. |
| 2026-04-14 | [Entrusted Loans — Multiple Different Principals Funding the Same Borrower](./2026-04-14_multiple-principals-same-borrower/README.md) | Flags borrowers receiving entrusted-loan funding from multiple distinct principals, highlighting look-through concentration risk. |
| 2026-05-04 | [SME Corporate Loans — Time from Origination to NPL](./2026-05-04_sme-loan-time-to-npl/README.md) | Measures time-to-default and flags early default loans, indicating underwriting or fraud risk. |
| 2026-08-15 | [SME Operating Cash Flows Primarily Sourced from Related Enterprises](./2026-08-15_sme-related-party-cashflow/README.md) | Identifies SME borrowers whose pre-origination operating inflows are predominantly sourced from related enterprises, highlighting business-independence and cash-flow authenticity risks. |
| 2026-08-30 | [Corporate Loans — Interest Collection Configuration Anomaly Review](./2026-08-30_corporate-loan-interest-collection-review/README.md) | Builds a review population of corporate loans with selected interest-period configurations and exposes pricing, overdue-interest, repayment and agreement-linkage fields for detecting potential interest collection anomalies. |
| 2026-09-06 | [Newly Originated Loans — Short-Term Credit Deterioration Detection](./2026-09-06_new-loan-short-term-deterioration/README.md) | Identifies newly originated loans that become overdue or materially deteriorate within approximately one year, supporting underwriting-quality and early-warning analysis. |
| 2026-09-13 | [Credit Operations Alerts — Overdue Investigation Response Monitoring](./2026-09-13_overdue-credit-operations-investigation/README.md) | Identifies SME credit-monitoring alerts where investigation or feedback handling exceeds the required response period, supporting operational-control and SLA monitoring. |
| 2026-10-11 | [Loan Disbursement — Potential Entrusted Payment Non-Compliance Detection](./2026-10-11_entrusted-payment-compliance/README.md) | Identifies corporate loans with potentially non-compliant entrusted payments by comparing contractual payment instructions, actual fund transfers, and post-disbursement account balances. |
| 2026-10-25 | [Potential Funding of Bank Acceptance Margins from Corporate Loans](./2026-10-25_bank-acceptance-margin-funding/README.md) | Flags corporate loan disbursements shortly preceding bank acceptance margin deposits by the same borrower for potential loan-proceeds misuse review; does not establish actual funds flow. |
| 2026-11-01 | [Potential Funding of Bank Acceptance Margins from Related-Party Corporate Loans](./2026-11-01_related-party-loan-margin-funding/README.md) | Flags bank acceptance margin deposits shortly after corporate loan disbursements to different companies in the same credit group, requiring funds-flow verification. |
| 2026-11-29 | [Corporate Loan Collateral — Unchanged Valuations Across Three Consecutive Appraisals](./2026-11-29_collateral-valuation-stagnation/README.md) | Flags collateral linked to outstanding corporate loans where the three most recent valid appraisals report identical non-zero values, supporting valuation-governance reviews. |

_(New models added daily. See commit history or Releases for changelog.)_

---

## Research Roadmap

Planned research directions, not completed or released results:

1. Accounting-Aware Fund-Flow Graph / Graph-Based Financial Auditing
2. SEC AAER and XBRL Financial Misconduct Benchmark
3. Regulatory Enforcement Analytics

No internal bank audit report, customer or transaction data, internal SQL, or private evidence matrix is included.

## Reproducibility and Research Integrity

Project READMEs identify data provenance, licensing considerations, execution instructions, evaluation scope, and known limitations. Public datasets remain subject to their own terms. A reproducible script or notebook does not by itself establish independent validation or real-world institutional effectiveness. Synthetic-data tests are labeled as such.

See [research release guidelines](research/RESEARCH_RELEASE_GUIDELINES.md) for project statuses and publication practices.

## How to Cite

- **Repository software:** use the repository [CITATION.cff](CITATION.cff) when reusing its code.
- **Published paper:** cite the relevant DOI-listed publication for its specific research claims.
- **Regulatory comment:** cite the official Regulations.gov record and the relevant released document when discussing the submission.
- **Companion notebook:** cite the project-specific software record or public notebook when reusing that implementation. Do not treat the related paper as a citation for code it did not provide.

## License

The repository's code is licensed under [Apache License 2.0](LICENSE). This does not relicense third-party datasets or publisher materials; check each source's terms.

## Author and Academic Contact

**Lixin Zhang, FRM** — Independent financial risk researcher, FinRiskLab.

Research interests: explainable AI, financial risk analytics, graph-based financial auditing, regulatory technology, and evidence-based risk assessment.

- Website: [finrisklab.dev](https://finrisklab.dev)
- GitHub: [@ZhangLixin0714](https://github.com/ZhangLixin0714)

The repository presents independent work and does not claim employer, institutional, or regulatory endorsement.
