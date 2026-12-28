# Empirical results — AI in patenting

- Source: `new_membership_checkpoints` from the NEW repository (`/home/jovyan/integrated_ai_diffusion_outputs/matched_applicant_footprints`).
- Cohort: first qualifying family filing from 2018-01-01 through 2026-09-09, mature quarters through 2024Q4.
- AIPat measures technical AI content, **not** LLM-assisted legal drafting.
- All DiD/SDiD/panel contrasts are exploratory associations, **not identified causal effects**.

## 1. Baseline DiD and falsification
- EP / AlphaFold_short_to_2022Q3: gap change **-0.391 pp**; HAC(4) p=0.0630, pre/post quarters 14/4; minimum score coverage=0.936.
- EP / AlphaFold_extended: gap change **0.133 pp**; HAC(4) p=0.6785, pre/post quarters 14/13; minimum score coverage=0.908.
- ALL / AlphaFold_short_to_2022Q3: gap change **0.119 pp**; HAC(4) p=0.0061, pre/post quarters 14/4; minimum score coverage=0.926.
- ALL / AlphaFold_extended: gap change **0.034 pp**; HAC(4) p=0.4797, pre/post quarters 14/13; minimum score coverage=0.780.
- ALL_EX_CN / AlphaFold_short_to_2022Q3: gap change **0.324 pp**; HAC(4) p=0.0008, pre/post quarters 14/4; minimum score coverage=0.776.
- ALL_EX_CN / AlphaFold_extended: gap change **0.429 pp**; HAC(4) p=0.0004, pre/post quarters 14/13; minimum score coverage=0.392.
- ALL_NON_CN_FIRST / AlphaFold_short_to_2022Q3: gap change **0.315 pp**; HAC(4) p=0.0015, pre/post quarters 14/4; minimum score coverage=0.841.
- ALL_NON_CN_FIRST / AlphaFold_extended: gap change **0.423 pp**; HAC(4) p=0.0005, pre/post quarters 14/13; minimum score coverage=0.425.

## 2. Synthetic DiD
- EP / through 2022Q3: tau=-0.135 pp, pre-fit RMSE=0.342 pp; status=exploratory; not causal.
- EP / through 2024Q4: tau=0.039 pp, pre-fit RMSE=0.342 pp; status=exploratory; not causal.
- ALL / through 2022Q3: tau=-0.033 pp, pre-fit RMSE=0.147 pp; status=exploratory; not causal.
- ALL / through 2024Q4: tau=-0.407 pp, pre-fit RMSE=0.147 pp; status=exploratory; not causal.
- ALL_EX_CN / through 2022Q3: tau=-0.052 pp, pre-fit RMSE=0.361 pp; status=exploratory; not causal.
- ALL_EX_CN / through 2024Q4: tau=0.004 pp, pre-fit RMSE=0.361 pp; status=exploratory; not causal.
- ALL_NON_CN_FIRST / through 2022Q3: tau=-0.048 pp, pre-fit RMSE=0.362 pp; status=exploratory; not causal.
- ALL_NON_CN_FIRST / through 2024Q4: tau=0.019 pp, pre-fit RMSE=0.362 pp; status=exploratory; not causal.

## 3. Descriptive six-field panel
- ai_share_pp: biotech vs mean(other five) shift=-0.472 percentage points; p=0.0143.
- mean_ai_score_100: biotech vs mean(other five) shift=-0.502 scaled score points; p=0.0103.
- log1p_families: biotech vs mean(other five) shift=0.179 log(1+families); p=0.0000.
- log1p_scored: biotech vs mean(other five) shift=0.192 log(1+scored); p=0.0000.
- coverage: biotech vs mean(other five) shift=0.013 fraction; p=0.1158.
- Descriptive per-field (no event) trends: `06_intervention_free_field_trends.csv`.

## 4. China
- CN-first global representatives: 6,501,289 of 8,280,895; changed selections in ALL_EX_CN: 122,472, of which scored replacement representatives: 7,483.

## 5. Geographic diffusion
- Filing-authority HHI cells: 168 (available only with all-member checkpoints).
- Inventor/applicant origin HHI export rows (separate geographic sample): 0; existing FE model rows: 0.

## 5A. Geographic robustness: China, mature family cohorts and trends
- Biotechnology filing-office HHI 2018–19 to 2023–24: 0.11449; China-share Shapley component 0.10249, non-CN-office component 0.01199.
- Family follow-up 365 days: 7,426,370 mature families through 2024Q4; CN-only family share=0.7587.
- Family follow-up 548 days: 7,426,370 mature families through 2024Q4; CN-only family share=0.7583.
- Family follow-up 730 days: 6,883,265 mature families through 2024Q2; CN-only family share=0.7565.
- HHI gap trend application_filing_quarter_all_offices: slope 0.001220 per quarter; HAC p=0.4150, BH adjusted p=0.4752; 2018Q1–2024Q4.
- HHI gap trend application_filing_quarter_exCN_offices: slope 0.001001 per quarter; HAC p=0.0000, BH adjusted p=0.0000; 2018Q1–2024Q4.
- HHI gap trend family_equal_all_offices_365d: slope 0.003494 per quarter; HAC p=0.0002, BH adjusted p=0.0004; 2018Q1–2024Q4.
- HHI gap trend family_equal_all_offices_548d: slope 0.003454 per quarter; HAC p=0.0002, BH adjusted p=0.0005; 2018Q1–2024Q4.
- HHI gap trend family_equal_all_offices_730d: slope 0.002645 per quarter; HAC p=0.0006, BH adjusted p=0.0011; 2018Q1–2024Q2.
- HHI gap trend family_equal_nonCN_fixed_original_weights_365d: slope 0.001726 per quarter; HAC p=0.0359, BH adjusted p=0.0540; 2018Q1–2024Q4.
- HHI gap trend family_equal_nonCN_fixed_original_weights_548d: slope 0.001538 per quarter; HAC p=0.0430, BH adjusted p=0.0622; 2018Q1–2024Q4.
- HHI gap trend family_equal_nonCN_fixed_original_weights_730d: slope 0.000795 per quarter; HAC p=0.1226, BH adjusted p=0.1614; 2018Q1–2024Q2.
- HHI gap trend family_equal_nonCN_reweighted_retained_365d: slope 0.002149 per quarter; HAC p=0.0128, BH adjusted p=0.0220; 2018Q1–2024Q4.
- HHI gap trend family_equal_nonCN_reweighted_retained_548d: slope 0.001964 per quarter; HAC p=0.0142, BH adjusted p=0.0239; 2018Q1–2024Q4.
- HHI gap trend family_equal_nonCN_reweighted_retained_730d: slope 0.001157 per quarter; HAC p=0.0276, BH adjusted p=0.0445; 2018Q1–2024Q2.
- HHI gap trend family_office_pair_unweighted_365d: slope 0.002190 per quarter; HAC p=0.2785, BH adjusted p=0.3424; 2018Q1–2024Q4.
- HHI gap trend family_office_pair_unweighted_548d: slope 0.001731 per quarter; HAC p=0.3753, BH adjusted p=0.4363; 2018Q1–2024Q4.
- HHI gap trend family_office_pair_unweighted_730d: slope -0.000145 per quarter; HAC p=0.9149, BH adjusted p=0.9272; 2018Q1–2024Q2.
- Equal-sample-size family rarefaction (548-day cohort): gap slope 0.003234; HAC p=0.0003.
- Filing-office application quarters and first-filing family cohorts are **different estimands**, not directly interchangeable. Non-CN analysis omits CN protection offices and may alter the family sample; mature windows are enforced on whole quarters.

## 5B. Family size and international expansion
- Application-source coverage: `full_family_export_from_new_repository`; six-field membership is **not total PATSTAT family size** unless a complete export is provided.
- 548-day publication-buffer family mean_apps_per_family: biotechnology-minus-five slope -0.01099/quarter; HAC p=0.0000, BH adjusted p=0.0000; 2018Q1--2023Q2.
- 548-day publication-buffer family mean_offices_per_family: biotechnology-minus-five slope -0.00804/quarter; HAC p=0.0006, BH adjusted p=0.0024; 2018Q1--2023Q2.
- 548-day publication-buffer family share_2plus_apps: biotechnology-minus-five slope -0.00013/quarter; HAC p=0.6188, BH adjusted p=0.7217; 2018Q1--2023Q2.
- 548-day publication-buffer family share_2plus_offices: biotechnology-minus-five slope -0.00006/quarter; HAC p=0.7974, BH adjusted p=0.8392; 2018Q1--2023Q2.
- 548-day publication-buffer family share_3plus_apps: biotechnology-minus-five slope -0.00040/quarter; HAC p=0.0910, BH adjusted p=0.1480; 2018Q1--2023Q2.
- Main and CN-exclusion variants, 365/548/730-day cohorts, early/recent levels and the 2018/2024 exclusion tests are saved in `08E_*` and `08F_*` tables. Non-CN-first and exclude-CN-offices are distinct samples.
- Recent publication incompleteness can create an artificial decline in observed application counts. The 548-day publication buffer is an additional sensitivity, not proof of full publication coverage.

## 6. Historical research footprint
- ALL: known historical size for 1,200,684 of 8,280,895 families; small=106,164, large=976,367, zero-prior=29,647.
- EP: known historical size for 147,540 of 340,609 families; small=4,009, large=136,818, zero-prior=665.

## 7. Interpretation and limits
- The introduction of AlphaFold is a scientific milestone, not randomized or universal firm-level treatment.
- ChatGPT is a separate candidatee milestone; the AIPat score is not an LLM drafting detector.
- A postperiod coefficient cannot distinguish immediate innovation from delayed diffusion or secular trends.
- Alternative controls, pretrends, pseudo-events, synthetic fit, China composition, AIPat score coverage and size history completeness jointly determine credibility.
- Origin-country HHI and patent-office HHI answer different geographic questions.
- Conclusions about democratization, firm-size effects, patent quality or societal innovation need extra direct evidence.
