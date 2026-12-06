# Risk-Based Customer Due Diligence: Maintaining Control Effectiveness While Reducing Redundant Verification

Lixin Zhang, FRM — Independent Financial Risk Researcher, FinRiskLab

## Regulatory submission

The independent technical public comment and companion technical appendix were submitted to FinCEN, U.S. Department of the Treasury, on December 2, 2026, in response to *Customer Due Diligence Requirements for Covered Financial Institutions* (Docket FINCEN-2026-0298; RIN 1506-AB78). The official Regulations.gov record lists the public comment as **FINCEN-2026-0298-0023**, received December 2, 2026, and displays two attachments: the public comment and technical appendix. [Official public comment record](https://www.regulations.gov/comment/FINCEN-2026-0298-0023). The submission tracking number is **mx6-3271-1880**; it is distinct from the public Comment ID. Public posting does not imply agency endorsement or policy adoption.

- [Public comment (8 pages)](documents/FinRiskLab_FinCEN_Public_Comment_Submission.pdf)
- [Technical appendix (13 pages)](documents/FinRiskLab_FinCEN_Technical_Appendix_Submission.pdf)

The official record displays both attachment entries. This repository's copies remain the submitted files; their bytes have not been independently compared against downloads from Regulations.gov. Statements in the submitted PDFs about the publication status of research files refer to the status at submission, not to later dissemination.

## Scope and limitations

The research addresses Q4 (reassessment triggers), Q9 (risk-based information collection), Q10 (confirmation records), and Section IX (incremental burden and control effectiveness). It emphasizes technology-neutral implementation, known-fact timing, traceable decisions and independent testing. The evidence includes 1,000 convenience-sampled Companies House PSC records, ten selected SEC filings, a limited GLEIF extract, six public enforcement actions involving five institutions, a 25-scenario fictional test harness, and hypothetical cost sensitivity calculations.

Only fictional test records and hypothetical cost inputs, outputs, and workbook are distributed in this companion package. Public registry extracts, original source documents, detailed evidence matrices, internal logs, private correspondence, tracking receipts, and historical drafts are excluded. The complete retained archive is not publicly distributed. This package therefore supports reproduction of the scripted tests and illustrative costs, not full independent reproduction of the public-data evidence analysis or validation of actual bank control effectiveness. The original study does not estimate real bank awareness lag, population prevalence, or realized industry cost savings.

## Reproduce the companion tests and cost arithmetic

Requires Python 3.10+; both scripts use the standard library. From the repository project directory:

```sh
python sixth_stage/scripts/cdd_control_test_final.py
python sixth_stage/scripts/cdd_cost_scenario_analysis_final.py
```

The control script uses `sixth_stage/derived/synthetic_cdd_test_scenarios_final.csv`, writes `cdd_control_test_results_final.csv` and `cdd_control_test_run_final.log` to the same directory, and exits nonzero if any assertion fails. The expected run is 25 passed and 0 failed. The cost script retains its historical output naming (`cost_scenario_inputs_v2.csv`, `cost_scenario_results_v2.csv`, `cost_scenario_source_notes_v2.csv`). Its scenario parameters are embedded in the script and correspond to the archived `cost_scenario_inputs_final.csv`; changing only the archived CSV will not change the script's assumptions. The final Excel workbook is in `sixth_stage/deliverables/`. The script calculates costs relative to the current relief baseline, and all assumptions are illustrative. The synthetic tests and cost script were rerun successfully from extracted copies on December 2, 2026; retained result and log bytes matched for the included outputs. The 25 tests assess predetermined logic only, not real-world detection performance or compliance effectiveness. No new research or changes to original code were made.

Verify `SHA256SUMS.txt` from the project directory using `sha256sum -c SHA256SUMS.txt` before running the scripts; the scripts can overwrite their own outputs. The manifest covers only the public companion files, not the full retained project archive.

The manifest is the integrity record for the immutable `fincen-cdd-2026-v1.0.0` ZIP, not a checksum manifest for every later `main`-branch state. After that release, this project README was updated to add the official public Comment ID; its current `main` copy therefore differs from the archived README. All other released project files remain byte-for-byte unchanged. Run `sha256sum -c SHA256SUMS.txt` against the extracted v1.0.0 ZIP to verify the 13 manifest-listed files; the manifest does not hash itself.


## Citation

Zhang, L. (2026). *Risk-Based Customer Due Diligence: Maintaining Control Effectiveness While Reducing Redundant Verification*. Independent technical public comment and technical appendix submitted to FinCEN, December 2, 2026, Docket FINCEN-2026-0298, public Comment ID FINCEN-2026-0298-0023. See `CITATION.cff` for companion citation metadata.

This is independent research conducted in a personal capacity, not on behalf of any employer or financial institution. No confidential employer or customer information was used. [FinRiskLab](https://finrisklab.dev/).
