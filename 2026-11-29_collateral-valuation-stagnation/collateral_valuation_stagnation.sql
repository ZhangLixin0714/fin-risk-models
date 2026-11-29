
/* =====================================================================
   Model: Corporate Loan Collateral — Unchanged Valuations Across
          Three Consecutive Appraisals
   Date: 2026-11-29
   Dialect: PostgreSQL reference SQL (not production validated)

   Identify collateral linked to outstanding corporate loans whose
   three most recent valid, non-zero appraisal values are identical.
   A flag calls for appraisal-governance review; it is not proof of
   misconduct or overvaluation.
   ===================================================================== */

WITH params AS (
    SELECT
        CAST(:REPORT_DATE AS DATE) AS report_date,
        CAST(:OBS_START_DATE AS DATE) AS obs_start_date,
        CAST(:RELATIONSHIP_AS_OF_DATE AS DATE) AS relationship_as_of_date,
        CAST(:TARGET_GUARANTEE_TYPE AS VARCHAR(40)) AS target_guarantee_type,
        CAST(:INVALID_APPRAISAL_DATE AS DATE) AS invalid_appraisal_date
),

/* 1. Non-zero corporate loans and contracts in the reporting snapshot. */
loan_base AS (
    SELECT
        l.loan_id,
        l.loan_note_id,
        l.loan_contract_id,
        l.contract_modifier,
        l.customer_id,
        l.org_id,
        l.product_id,
        l.gl_account,
        ABS(l.principal_balance) AS principal_balance,
        ABS(l.overdue_principal_balance) AS overdue_principal_balance,
        l.interest_start_date,
        l.maturity_date,
        l.loan_status,
        l.five_grade_classification,
        c.contract_amount,
        ABS(c.outstanding_contract_balance) AS contract_outstanding_balance,
        c.contract_date,
        c.guarantee_type_code,
        c.business_type_code
    FROM corporate_loan_snapshot l
    INNER JOIN corporate_loan_contract_snapshot c
        ON c.loan_contract_id = l.loan_contract_id
       AND c.contract_modifier = l.contract_modifier
       AND c.snapshot_date = l.snapshot_date
    CROSS JOIN params p
    WHERE l.snapshot_date = p.report_date
      AND l.interest_start_date BETWEEN p.obs_start_date AND p.report_date
      AND l.principal_balance <> 0
      AND c.outstanding_contract_balance <> 0
      AND c.guarantee_type_code = p.target_guarantee_type
),

/* 2. Choose the largest same-day transaction per loan, for context.
      Select before collateral joins so other assets are not discarded. */
ranked_loan_events AS (
    SELECT
        b.loan_id,
        t.transaction_date,
        t.transaction_timestamp,
        t.transaction_code,
        t.transaction_amount,
        t.counterparty_id,
        t.counterparty_name,
        t.counterparty_account_id,
        ROW_NUMBER() OVER (
            PARTITION BY b.loan_id
            ORDER BY t.transaction_amount DESC,
                     t.transaction_timestamp DESC,
                     t.transaction_id DESC
        ) AS event_rank
    FROM loan_base b
    INNER JOIN loan_transaction_events t
        ON t.loan_id = b.loan_id
       AND t.transaction_date = b.interest_start_date
),

selected_loan_event AS (
    SELECT *
    FROM ranked_loan_events
    WHERE event_rank = 1
),

/* 3. Valid collateral-to-contract links as of the relationship date. */
linked_collateral AS (
    SELECT DISTINCT
        b.loan_id,
        r.asset_id,
        r.collateral_contract_id,
        r.pledge_ratio
    FROM loan_base b
    INNER JOIN loan_collateral_links r
        ON r.loan_contract_id = b.loan_contract_id
       AND r.contract_modifier = b.contract_modifier
    CROSS JOIN params p
    WHERE r.valid_from <= p.relationship_as_of_date
      AND (r.valid_to > p.relationship_as_of_date OR r.valid_to IS NULL)
),

/* 4. Rank valid non-zero appraisals by date, with stable tie-breaking.
      Do not assume that three records mean three distinct dates. */
ranked_appraisals AS (
    SELECT
        a.asset_id,
        a.appraisal_date,
        a.appraised_value,
        ROW_NUMBER() OVER (
            PARTITION BY a.asset_id
            ORDER BY a.appraisal_date DESC, a.appraisal_id DESC
        ) AS appraisal_rank
    FROM collateral_appraisal_history a
    CROSS JOIN params p
    WHERE a.appraisal_date IS NOT NULL
      AND a.appraised_value IS NOT NULL
      AND a.appraised_value <> 0
      AND a.appraisal_date <= p.report_date
      AND (p.invalid_appraisal_date IS NULL
           OR a.appraisal_date <> p.invalid_appraisal_date)
),

/* 5. Pivot the latest three appraisal records for each asset. */
last_three AS (
    SELECT
        asset_id,
        COUNT(*) AS appraisal_count,
        MAX(CASE WHEN appraisal_rank = 1 THEN appraisal_date END)
            AS latest_appraisal_date,
        MAX(CASE WHEN appraisal_rank = 1 THEN appraised_value END)
            AS latest_appraised_value,
        MAX(CASE WHEN appraisal_rank = 2 THEN appraisal_date END)
            AS previous_appraisal_date,
        MAX(CASE WHEN appraisal_rank = 2 THEN appraised_value END)
            AS previous_appraised_value,
        MAX(CASE WHEN appraisal_rank = 3 THEN appraisal_date END)
            AS third_latest_appraisal_date,
        MAX(CASE WHEN appraisal_rank = 3 THEN appraised_value END)
            AS third_latest_appraised_value
    FROM ranked_appraisals
    WHERE appraisal_rank <= 3
    GROUP BY asset_id
),

/* 6. Require exactly three valid records and identical values. */
unchanged_collateral AS (
    SELECT *
    FROM last_three
    WHERE appraisal_count = 3
      AND latest_appraised_value = previous_appraised_value
      AND previous_appraised_value = third_latest_appraised_value
),

/* 7. Choose one organizational label effective at report date. */
ranked_org AS (
    SELECT
        o.org_id,
        o.region_name,
        o.branch_name,
        o.subbranch_name,
        o.valid_from,
        ROW_NUMBER() OVER (
            PARTITION BY o.org_id
            ORDER BY o.valid_from DESC
        ) AS org_rank
    FROM organization_hierarchy o
    CROSS JOIN params p
    WHERE o.valid_from <= p.report_date
      AND (o.valid_to > p.report_date OR o.valid_to IS NULL)
)

SELECT
    o.region_name AS level1_branch,
    o.branch_name AS level2_branch,
    o.subbranch_name,
    b.org_id,
    b.business_type_code,
    b.product_id,
    pc.product_name,
    b.gl_account,
    b.loan_id,
    b.loan_note_id,
    b.loan_contract_id,
    b.contract_modifier,
    b.customer_id,
    cu.customer_name,
    cu.enterprise_size_category,
    b.principal_balance,
    b.overdue_principal_balance,
    b.interest_start_date,
    b.maturity_date,
    b.loan_status,
    b.five_grade_classification,
    b.contract_amount,
    b.contract_outstanding_balance,
    b.contract_date,
    b.guarantee_type_code,
    e.transaction_date AS matched_event_date,
    e.transaction_timestamp AS matched_event_timestamp,
    e.transaction_code,
    e.transaction_amount,
    e.counterparty_id,
    e.counterparty_name,
    e.counterparty_account_id,
    lc.collateral_contract_id,
    lc.pledge_ratio,
    lc.asset_id,
    a.asset_name,
    v.latest_appraisal_date,
    v.latest_appraised_value,
    v.previous_appraisal_date,
    v.previous_appraised_value,
    v.third_latest_appraisal_date,
    v.third_latest_appraised_value,
    'THREE_CONSECUTIVE_UNCHANGED_APPRAISALS' AS review_flag
FROM loan_base b
INNER JOIN linked_collateral lc
    ON lc.loan_id = b.loan_id
INNER JOIN unchanged_collateral v
    ON v.asset_id = lc.asset_id
LEFT JOIN collateral_asset_master a
    ON a.asset_id = lc.asset_id
LEFT JOIN selected_loan_event e
    ON e.loan_id = b.loan_id
LEFT JOIN corporate_customer_master cu
    ON cu.customer_id = b.customer_id
LEFT JOIN product_catalog pc
    ON pc.product_id = b.product_id
LEFT JOIN ranked_org o
    ON o.org_id = b.org_id
   AND o.org_rank = 1
ORDER BY
    o.region_name, o.branch_name, b.customer_id,
    b.loan_note_id, lc.asset_id;
