#!/usr/bin/env python3
"""Reproducible, hypothetical CDD cost sensitivity inputs and calculations.

No case is a U.S. bank cost estimate. Current-relief adoption is explicitly
assumed so savings already realized under FIN-2026-R001 are not attributed to
the 2026 NPRM a second time. FinCEN's 2024 PRA 40-120 minute burden estimate (80-minute midpoint) is
source context only and is not a repeat-check time input.
"""
from pathlib import Path
import csv
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'derived'
SCENARIOS=[
 {'scenario':'Low illustration','potential_repeat_openings_pre_relief':2500,'relief_already_adopted_share':0.70,'proposal_incremental_adoption_gap_share':0.25,'hypothetical_repeat_check_minutes':15,'hypothetical_exception_rate':0.10,'hypothetical_exception_minutes':90,'hypothetical_loaded_hourly_labor_usd':45,'hypothetical_annual_vendor_cost_usd':10000,'hypothetical_one_time_system_cost_usd':100000,'hypothetical_annual_system_maintenance_usd':15000,'hypothetical_annual_training_usd':5000,'hypothetical_annual_independent_testing_usd':3000},
 {'scenario':'Base illustration','potential_repeat_openings_pre_relief':10000,'relief_already_adopted_share':0.50,'proposal_incremental_adoption_gap_share':0.50,'hypothetical_repeat_check_minutes':25,'hypothetical_exception_rate':0.08,'hypothetical_exception_minutes':120,'hypothetical_loaded_hourly_labor_usd':60,'hypothetical_annual_vendor_cost_usd':50000,'hypothetical_one_time_system_cost_usd':300000,'hypothetical_annual_system_maintenance_usd':60000,'hypothetical_annual_training_usd':18000,'hypothetical_annual_independent_testing_usd':12000},
 {'scenario':'High illustration','potential_repeat_openings_pre_relief':50000,'relief_already_adopted_share':0.20,'proposal_incremental_adoption_gap_share':0.60,'hypothetical_repeat_check_minutes':40,'hypothetical_exception_rate':0.15,'hypothetical_exception_minutes':180,'hypothetical_loaded_hourly_labor_usd':80,'hypothetical_annual_vendor_cost_usd':200000,'hypothetical_one_time_system_cost_usd':1000000,'hypothetical_annual_system_maintenance_usd':250000,'hypothetical_annual_training_usd':90000,'hypothetical_annual_independent_testing_usd':60000},
]
SOURCE_NOTES=[
 {'source':'Federal Register 2024 PRA renewal','official_reference':'FR Doc. 2024-03965; 89 FR 14148-14149; footnotes 15-18','fact':'40-120 minutes, midpoint 80 minutes: FinCEN burden estimate traced to prior industry comment; included in 2020 renewal and repeated in 2024. Not ABA-measured and not repeat-opening time.','use_in_model':'Context only. Not used as hypothetical_repeat_check_minutes.','url':'https://www.govinfo.gov/content/pkg/FR-2024-02-26/html/2024-03965.htm'},
 {'source':'ABA 2024 PRA comment','official_reference':'Apr. 26, 2024; pp. 3-5 (overall n=143 p.3; time n=119 p.4; volume n=141 p.5)','fact':'143 overall responses (p.3); 119 time-estimate responses, 53% disagreed (p.4); 141 account-volume responses, 92% disagreed and 94% of dissenters said very low (p.5).','use_in_model':'Denominator context only; not a repeat-check time study.','url':'https://www.aba.com/advocacy/policy-analysis/ltr-to-fincen-cdd-pra-2024-apr'},
 {'source':'FinCEN 2026 NPRM Section IX.A.2.a and IX.F','official_reference':'91 FR 74523-74530','fact':'Primary incremental baseline combines original rule as currently interpreted and February 2026 relief; pre-relief per-account requirement is an alternative comparison. Requests data on adoption of relief, repeat openings, time and costs.','use_in_model':'Model distinguishes pre-relief potential, relief already adopted, and hypothetical remaining incremental gap.','url':'https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23614.htm'},
 {'source':'Scenario assumptions','official_reference':'Project-developed, not empirical','fact':'Repeat volume, current relief adoption, incremental gap, repeat-check minutes, exception rates/times, labor and all cost values are hypothetical.','use_in_model':'Sensitivity mechanics only; not U.S. bank actual cost or savings estimate.','url':''},
]

def calc(x):
 p=x['potential_repeat_openings_pre_relief'];a=x['relief_already_adopted_share'];g=x['proposal_incremental_adoption_gap_share'];t=x['hypothetical_repeat_check_minutes'];q=x['hypothetical_exception_rate'];u=x['hypothetical_exception_minutes'];w=x['hypothetical_loaded_hourly_labor_usd']
 v=x['hypothetical_annual_vendor_cost_usd'];s=x['hypothetical_one_time_system_cost_usd'];m=x['hypothetical_annual_system_maintenance_usd'];training=x['hypothetical_annual_training_usd'];testing=x['hypothetical_annual_independent_testing_usd']
 checks_current=p*a; remaining=p*(1-a); incremental=remaining*g
 gross_pre=p*t/60*w; already_relief=checks_current*t/60*w; gross_incremental=incremental*t/60*w
 exc=incremental*q; exc_hours=exc*u/60; exc_labor=exc_hours*w
 recurring=v+m+training+testing; y1=gross_incremental-exc_labor-recurring-s; steady=gross_incremental-exc_labor-recurring
 contribution_per_check=t/60*w-q*u/60*w
 be_y1=(recurring+s)/contribution_per_check if contribution_per_check>0 else None
 be_steady=recurring/contribution_per_check if contribution_per_check>0 else None
 cap=incremental
 be_y1_feasible=(be_y1 is not None and be_y1<=cap)
 be_steady_feasible=(be_steady is not None and be_steady<=cap)
 return {**x,'hypothetical_checks_already_avoided_under_relief':checks_current,'hypothetical_checks_remaining_before_proposal':remaining,'hypothetical_incremental_checks_avoided_due_to_proposal_scenario':incremental,'pre_relief_gross_labor_savings_counterfactual_usd':gross_pre,'gross_labor_savings_already_reflected_in_relief_scenario_usd':already_relief,'incremental_gross_labor_savings_vs_current_relief_usd':gross_incremental,'incremental_exception_cases':exc,'incremental_exception_hours':exc_hours,'incremental_exception_labor_usd':exc_labor,'incremental_annual_vendor_and_maintenance_usd':v+m,'hypothetical_annual_training_usd':training,'hypothetical_annual_independent_testing_usd':testing,'incremental_annual_recurring_total_usd':recurring,'incremental_one_time_system_cost_usd':s,'incremental_year1_net_sensitivity_usd':y1,'incremental_steady_state_net_sensitivity_usd':steady,'year1_break_even_incremental_avoided_checks':be_y1,'steady_state_break_even_incremental_avoided_checks':be_steady,'realistically_avoidable_incremental_check_cap':cap,'year1_break_even_within_avoidable_cap':be_y1_feasible,'steady_state_break_even_within_avoidable_cap':be_steady_feasible,'break_even_interpretation':'If required break-even checks exceed the scenario’s realistically avoidable incremental-check cap, break-even is unattainable under these fixed assumptions.'}

def write_csv(path,rows):
 fields=list(rows[0])
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  wri=csv.DictWriter(f,fieldnames=fields);wri.writeheader();wri.writerows(rows)
if __name__=='__main__':
 OUT.mkdir(parents=True,exist_ok=True)
 write_csv(OUT/'cost_scenario_inputs_v2.csv',SCENARIOS)
 results=[calc(x) for x in SCENARIOS]
 write_csv(OUT/'cost_scenario_results_v2.csv',results)
 write_csv(OUT/'cost_scenario_source_notes_v2.csv',SOURCE_NOTES)
 for r in results: print(r['scenario'], 'incremental_checks=',r['hypothetical_incremental_checks_avoided_due_to_proposal_scenario'],'year1_net=',round(r['incremental_year1_net_sensitivity_usd'],2),'steady=',round(r['incremental_steady_state_net_sensitivity_usd'],2),'BE1=',round(r['year1_break_even_incremental_avoided_checks'],2),'BE1_within_cap=',r['year1_break_even_within_avoidable_cap'],'BE_ss_within_cap=',r['steady_state_break_even_within_avoidable_cap'])
