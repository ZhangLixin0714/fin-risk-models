
# Corporate Loan Collateral — Unchanged Valuations Across Three Consecutive Appraisals

**Date:** 2026-11-29
**Category:** Collateral Risk / Credit Risk Monitoring / Valuation Governance
**Model type:** Rule-based exception screening
**SQL dialect:** PostgreSQL reference implementation (not production validated)

## Objective

Identify collateral associated with outstanding corporate loans whose three most recent eligible appraisals report **exactly the same non-zero value**.

This may warrant a review of appraisal timeliness, independence, input data, or valuation-method consistency.

It does not by itself establish an inaccurate valuation or misconduct.

## Detection Logic

1. Select corporate loan records in the reporting-date snapshot with a non-zero principal balance, a non-zero outstanding contract balance, an interest start date within the observation window, and the configured guarantee type.
2. Link each loan contract to its associated collateral assets using relationships effective on `:RELATIONSHIP_AS_OF_DATE`.
3. For each asset, exclude appraisal records with missing or zero values, missing dates, and the configurable invalid-date marker.
4. Keep only appraisal records dated on or before `:REPORT_DATE` to prevent look-ahead bias.
5. Rank appraisals by date descending, using a unique appraisal ID to resolve same-date ties.
6. Require at least three eligible records; compare the latest three values.
7. Flag when `value_1 = value_2 = value_3` (exact numeric equality).
8. Return one row per qualifying loan/asset association, including the loan, borrower, institution, collateral, and all three appraisal dates and values.

**Important:** “Three appraisals” means three appraisal records, not necessarily three different dates. To require distinct appraisal dates, add a separate rule after validating the source data.

## Required Data

| Generic Table | Main Fields | Purpose |
|---|---|---|
| `corporate_loan_snapshot` | loan_id, loan_note_id, loan_contract_id, principal_balance, interest_start_date, snapshot_date | Corporate loan population |
| `corporate_loan_contract_snapshot` | loan_contract_id, contract_modifier, outstanding_contract_balance, guarantee_type_code | Contract exposure and guarantee type |
| `loan_collateral_links` | loan_contract_id, asset_id, collateral_contract_id, pledge_ratio, valid_from, valid_to | Collateral relationships |
| `collateral_appraisal_history` | asset_id, appraisal_id, appraisal_date, appraised_value | Historical appraisals |
| `collateral_asset_master` | asset_id, asset_name | Collateral information |
| `loan_transaction_events` | loan_id, transaction_id, transaction_date, transaction_amount | Origination-day transaction context |
| `corporate_customer_master` | customer_id, customer_name, enterprise_size_category | Borrower information |
| `product_catalog` | product_id, product_name | Product information |
| `organization_hierarchy` | org_id, region_name, branch_name, subbranch_name | Branch hierarchy |

## Parameters

| Parameter | Description |
|---|---|
| `:REPORT_DATE` | Loan snapshot date and latest permissible appraisal date |
| `:OBS_START_DATE` | Earliest loan interest-start date |
| `:RELATIONSHIP_AS_OF_DATE` | Effective date for collateral-to-loan links |
| `:TARGET_GUARANTEE_TYPE` | Institution-specific collateral guarantee type |
| `:INVALID_APPRAISAL_DATE` | Optional invalid-date sentinel; NULL if none |

## Output Fields

The model provides:

- Branch and institution hierarchy;
- Borrower ID and borrower name;
- Loan note and contract identifiers;
- Product and accounting information;
- Outstanding and overdue principal;
- Loan risk classification;
- Collateral asset ID and name;
- Collateral agreement and pledge ratio;
- Latest appraisal date and value;
- Previous appraisal date and value;
- Third-latest appraisal date and value;
- Exception review indicator.

## Risk Interpretation

Three consecutive unchanged valuations may indicate:

- Appraisal information has not been adequately refreshed;
- Previously reported values have been carried forward;
- Independent valuation inputs require verification;
- Changes in collateral condition or market prices may not be reflected;
- Valuation-review procedures warrant further testing.

However, unchanged valuations can have legitimate explanations, including stable market conditions, rounding conventions or permitted valuation methodologies.

## Suggested Follow-up Procedures

1. Review the underlying appraisal reports.
2. Verify appraisal dates and valuation providers.
3. Compare collateral values with independent market indicators.
4. Examine collateral condition and legal status.
5. Confirm whether appraisal values were independently reassessed.
6. Review the bank's collateral valuation and periodic reassessment policies.
7. Assess the impact of any valuation issues on collateral coverage and credit risk.

## Limitations

- The model uses exact equality, not a percentage-change tolerance.
- Three records do not necessarily represent three different appraisal dates.
- Unchanged value does not automatically indicate overvaluation.
- The model does not independently verify market value.
- The same asset may be associated with multiple active loans.
- Currency, valuation units and collateral-sharing relationships require validation.
- The reference SQL has not been production-validated.

## Public Implementation Notes

The original source selected the three most recent eligible appraisals through separate joins. This version uses a single window-function ranking and pivot.

The original query also selected one output row per loan note after joining transactions and collateral. This could obscure additional collateral assets.

The public version selects the largest same-day transaction before collateral joins and retains separate qualifying loan/asset associations. Its output row count may therefore differ from the original.

A report-date cutoff and deterministic same-date ordering have also been added.

The model does not restrict the loan population solely to SMEs; enterprise size is included as a descriptive attribute.

## Disclaimer

This repository contains generalized financial risk-monitoring logic for research and educational purposes.

All institutional schemas and proprietary business codes have been replaced with illustrative structures. The model should be independently validated before operational use.

Publication must comply with applicable employer confidentiality, intellectual-property, and data-use requirements.
