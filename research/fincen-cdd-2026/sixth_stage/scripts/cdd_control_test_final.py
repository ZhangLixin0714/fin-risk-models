#!/usr/bin/env python3
"""Synthetic CDD control-design regression tests for the final review draft.

All organizations, customers, accounts and events are fictional. The script
checks deterministic expected behavior, not real-bank outcomes or accuracy.
"""
from __future__ import annotations
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / 'derived' / 'synthetic_cdd_test_scenarios_final.csv'
OUTPUT = ROOT / 'derived' / 'cdd_control_test_results_final.csv'
LOG = ROOT / 'derived' / 'cdd_control_test_run_final.log'

def b(row, key):
    return str(row.get(key, '')).strip().lower() == 'true'

def evaluate(r):
    # Q9: lower risk does not remove the applicable information floor.
    if b(r, 'low_risk') and not b(r, 'mandatory_fields_complete'):
        return 'COMPLETE_REQUIRED_BASELINE_BEFORE_CLOSE', 'REQUIRED_INFORMATION_INCOMPLETE'

    # First-account steps are a positive collection path, not a closure of an
    # unrelated unresolved risk event (the scenario is limited to onboarding).
    if b(r, 'first_account'):
        return 'INITIAL_IDENTIFY_VERIFY_AND_RECORD_CERTIFICATION', 'OPEN_ACCOUNT_AFTER_REQUIRED_STEPS'

    # Material reliability, accuracy, completeness or change issues always
    # outrank an institution's ordinary repeat-opening policy and confirmations.
    material_issue = (
        b(r, 'material_reliability_doubt') or b(r, 'material_error_present') or
        b(r, 'material_change') or b(r, 'information_incomplete') or
        (b(r, 'repeat_account') and not b(r, 'reliable_existing'))
    )
    if material_issue:
        if not b(r, 'routed_to_cdd'):
            return 'ROUTE_TRIGGER_ACKNOWLEDGE_AND_REIDENTIFY_VERIFY', 'HANDOFF_FAILURE_OPEN'
        if not b(r, 'mapping_complete'):
            return 'REIDENTIFY_VERIFY_AND_LINK_ALL_ACCOUNTS', 'OPEN_CDD_REVIEW'
        if b(r, 'information_incomplete'):
            action = ('REIDENTIFY_VERIFY_REPAIR_OMISSION_AND_PRESERVE_CORRECTION'
                      if b(r, 'historical_correction_only') else
                      'REIDENTIFY_VERIFY_AND_REPAIR_OMISSION')
            return action, 'OPEN_CDD_REVIEW'
        if b(r, 'material_error_present') and b(r, 'historical_correction_only'):
            return 'REIDENTIFY_VERIFY_AND_PRESERVE_HISTORICAL_CORRECTION', 'OPEN_CDD_REVIEW'
        if r.get('confirmation') == 'conflict':
            return 'REIDENTIFY_VERIFY_RESOLVE_CONFLICT_AND_RECORD', 'CONFLICT_REVIEW_OPEN'
        if b(r, 'material_error_present'):
            return 'REIDENTIFY_VERIFY_RESOLVE_MATERIAL_CONFLICT', 'CONFLICT_REVIEW_OPEN'
        if b(r, 'overdue'):
            return 'ESCALATE_OVERDUE_REVIEW_WITH_OWNER_AND_REASON', 'OVERDUE_OPEN'
        if b(r, 'material_change'):
            return 'REIDENTIFY_VERIFY_UPDATE_RISK_PROFILE', 'OPEN_CDD_REVIEW'
        if b(r, 'historical_correction_only'):
            return 'REIDENTIFY_VERIFY_AND_PRESERVE_HISTORICAL_CORRECTION', 'OPEN_CDD_REVIEW'
        return 'REIDENTIFY_VERIFY_RELIABILITY_DOUBT', 'OPEN_CDD_REVIEW'

    # Handoff, mapping, overdue work, semantic conflicts and non-independent
    # evidence remain open before any policy/reuse branch can complete.
    if not b(r, 'routed_to_cdd'):
        return 'ROUTE_TRIGGER_ACKNOWLEDGE_AND_REVIEW', 'HANDOFF_FAILURE_OPEN'
    if not b(r, 'mapping_complete'):
        return 'LINK_AFFECTED_ACCOUNTS_AND_REVIEW', 'MAPPING_FAILURE_OPEN'
    if b(r, 'overdue'):
        return 'ESCALATE_OVERDUE_REVIEW_WITH_OWNER_AND_REASON', 'OVERDUE_OPEN'
    if b(r, 'semantic_conflict'):
        return 'MAP_DEFINITIONS_AND_OPEN_UNRESOLVED_REVIEW', 'UNRESOLVED_SEMANTIC_CONFLICT'
    if b(r, 'duplicate_source'):
        return 'TRACE_PROVENANCE_DEDUPLICATE_SOURCE_AND_REVIEW', 'EVIDENCE_NOT_INDEPENDENT'
    if b(r, 'historical_correction_only'):
        return 'VERSION_CORRECTION_PRESERVE_HISTORY_NO_NEW_CHANGE_EVENT', 'CURRENT_INFORMATION_REVIEWED'
    if b(r, 'identity_verified') and not b(r, 'status_evidence_sufficient'):
        return 'KEEP_IDENTITY_VERIFICATION_AND_BO_STATUS_AS_SEPARATE_RESULTS', 'BO_STATUS_UNRESOLVED'
    if not b(r, 'evidence_sufficient'):
        return 'KEEP_UNRESOLVED_AND_REQUEST_PROPORTIONATE_EVIDENCE', 'UNRESOLVED'

    # A risk-based refresh can be performed without relying on the prior
    # certification. Customer confirmation is conditional on choosing that
    # reliance path; it is not a universal refresh or repeat-opening step.
    if b(r, 'risk_based_refresh_required'):
        if b(r, 'confirmation_required_for_reliance'):
            if (r.get('confirmation') == 'confirmed' and
                b(r, 'prior_certification_available') and b(r, 'reliable_existing')):
                return 'REUSE_PRIOR_CERTIFICATION_RECORD_CONFIRMATION', 'REPEAT_CDD_COMPLETED'
            if b(r, 'alternative_information_basis_available'):
                return 'REIDENTIFY_VERIFY_USING_OTHER_APPLICABLE_INFORMATION_BASIS', 'OPEN_CDD_REVIEW'
            return 'REIDENTIFY_VERIFY_NO_RELIANCE_ON_PRIOR_CERTIFICATION', 'OPEN_CDD_REVIEW'
        return 'REIDENTIFY_VERIFY_WITHOUT_PRIOR_CERTIFICATION_RELIANCE', 'OPEN_CDD_REVIEW'

    # Institution policy may require fresh steps at every opening. That choice
    # never overrides unresolved operational/data issues checked above.
    if b(r, 'repeat_account') and b(r, 'institution_policy_reverify_each_account'):
        if r.get('mode') == '2016 baseline':
            return 'REIDENTIFY_VERIFY_AT_REPEAT_OPENING', 'REPEAT_CDD_COMPLETED'
        return 'REIDENTIFY_VERIFY_UNDER_INSTITUTION_POLICY', 'REPEAT_CDD_COMPLETED'

    if b(r, 'repeat_account'):
        if b(r, 'prior_certification_available') and b(r, 'reliable_existing'):
            return 'REUSE_PRIOR_INFORMATION_NO_CONFIRMATION_REQUIRED', 'REPEAT_CDD_COMPLETED'
        if b(r, 'alternative_information_basis_available'):
            return 'REVIEW_AND_USE_OTHER_APPLICABLE_INFORMATION_BASIS', 'INFORMATION_BASIS_REVIEWED'
        return 'OBTAIN_REQUIRED_INFORMATION_AND_VERIFY', 'INFORMATION_BASIS_REQUIRED'
    return 'NO_AUTOMATIC_CLOSURE_REVIEW_REQUIRED', 'OPEN_CDD_REVIEW'

def basis(r):
    return {
      '2016 baseline': 'Historical 31 CFR 1010.230 per-new-account requirement, subject to later relief.',
      '2026 relief': 'FIN-2026-R001: first account, known facts reasonably calling reliability into question, or risk-based ongoing CDD; confirmation only for the specified prior-certification reliance condition.',
      'proposed-rule question 9': 'Q9 concerns lower-risk tailoring; applicable core information and verification requirements remain distinct.',
      'enhanced control': 'Researcher-designed logic: event routing, account mapping, evidence basis, unresolved states and human review.'
    }.get(r.get('mode'), 'Researcher-designed synthetic control scenario.')

with INPUT.open(encoding='utf-8-sig', newline='') as f:
    scenarios = list(csv.DictReader(f))
results = []
for r in scenarios:
    action, state = evaluate(r)
    ok = action == r['expected_action'] and state == r['expected_state']
    results.append({
        'scenario_id': r['scenario_id'], 'mode': r['mode'], 'title': r['title'],
        'expected_action': r['expected_action'], 'actual_action': action,
        'expected_state': r['expected_state'], 'actual_state': state,
        'test_result': 'PASS' if ok else 'FAIL', 'evidence_basis': basis(r),
        'interpretation': 'Synthetic control-design logic only; not bank outcomes, model accuracy, or regulatory approval.'
    })
with OUTPUT.open('w', encoding='utf-8-sig', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=list(results[0]))
    writer.writeheader(); writer.writerows(results)
failed = [r for r in results if r['test_result'] != 'PASS']
log = {
    'input': str(INPUT.relative_to(ROOT)), 'output': str(OUTPUT.relative_to(ROOT)),
    'synthetic_scenarios': len(scenarios), 'assertions_passed': len(results)-len(failed),
    'assertions_failed': len(failed), 'failed_scenario_ids': [r['scenario_id'] for r in failed],
    'result': 'PASS' if not failed else 'FAIL',
    'scope': 'Fictional records only; validates expected scripted behavior, not actual bank controls, accuracy, or outcomes.'
}
LOG.write_text(json.dumps(log, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
print(json.dumps(log, indent=2, ensure_ascii=False))
if failed: sys.exit(1)
