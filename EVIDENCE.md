# Evidence checklist

## Already in `evidence/` (taken from your Adaption run)
| File | What it proves |
|---|---|
| 01_BEFORE_data_evaluation_quality_6_of_10 | BEFORE score: 6/10, 29 rows, word lengths |
| 02_BEFORE_domain_language_tone | Telugu 100%, domains and tone |
| 03, 04 column_mapping | prompt/completion mapped correctly |
| 05_recipes_selected | the four recipes used |
| 06_length_and_hallucination_mitigation | Concise length, hallucination mitigation on |
| 07, 08, 09 expand_* | 250 same-task rows, 0 and 0 for the other options |
| 10_launch_summary | cost 4 credits, 29 -> 279 rows |
| 11_job_running, 12_completion_email | the job ran and finished |
| 13_original_dataset_id, 14_adapted_dataset_271_rows_id | dataset IDs and row counts |
| 15_AFTER_quality_chart | 6.0 -> 7.3 (+21.7%) |
| 16_AFTER_grade_percentile | grade C -> B, percentile 7.5 -> 10.8 |
| 17_measure_domains_blueprint_link | domains and Blueprint link after the run |
`evidence/blueprint.md` has the blueprint text.

## Still to take (5 minutes, add to `evidence/`)
1. **18_dashboard_runs.png**: Adaption dashboard "Data & AutoScientist Runs" showing the original and "(augmented)" rows with Success.
2. **19_view_tab_sample_rows.png**: View tab with 2-3 rows (original prompt, original completion, enhanced completion).
3. **20_share_download_csv.png**: Share tab on the adapted dataset showing Download > CSV (optional).
4. **21_demo_running.png**: `demo/index.html` showing the UPI-fraud question (left "no match", right full answer).
5. **22_unstop_confirmation.png** (keep outside the repo): the Unstop confirmation or email after you submit.

## Do not include
Passwords, API keys, billing details. Screenshot 10 shows your name and credit balance; crop it if you prefer. The Unstop form screenshot and account-verification PDF are not part of the repo.
