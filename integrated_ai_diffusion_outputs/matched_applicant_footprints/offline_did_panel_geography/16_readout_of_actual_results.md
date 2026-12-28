# Offline results: DiD + three-scope panel + geographic dispersion

This report was generated entirely from existing local saved outputs. No PATSTAT queries were used.

## Sample coverage

| Scope | Families | Scored | Coverage |
|---|---:|---:|---:|
| EP | 340,609 | 315,702 | 92.7% |
| ALL | 8,280,895 | 7,811,082 | 94.3% |
| ALL_EX_CN | 1,902,078 | 1,446,494 | 76.0% |
| ALL_NON_CN_FIRST | 1,779,606 | 1,439,011 | 80.9% |

## Exploratory AlphaFold field-difference DiD

Outcome: change in biotechnology-minus-semiconductors AIPat-positive share (percentage points); 2021Q3 excluded.
| Scope | Change (pp) | 95% HAC CI (pp) | Approx. p-value | Coverage caveat |
|---|---:|---:|---:|---|
| EP | +0.133 | [-0.496, +0.762] | 0.678 | No <85% field-quarter detected |
| ALL | +0.034 | [-0.060, +0.129] | 0.48 | Low score coverage in at least one required field-quarter |
| ALL_EX_CN | +0.429 | [+0.193, +0.665] | 0.000369 | Low score coverage in at least one required field-quarter |

## Six-field panel fixed-effects sensitivity

The technology-FE + quarter-FE interaction equals the biotech-minus-unweighted-other-five field-gap change on balanced quarters.
| Scope | Six-field FE estimate (pp) | 95% HAC CI (pp) | Score coverage |
|---|---:|---:|---|
| EP | -0.159 | [-0.582, +0.263] | Warning: <85% in at least one field-quarter |
| ALL | -0.472 | [-0.850, -0.094] | Warning: <85% in at least one field-quarter |
| ALL_EX_CN | +0.079 | [-0.115, +0.274] | Warning: <85% in at least one field-quarter |

## Geographic dispersion

- Applications in the 2018–2024 mature-period filing-authority ranking: 9,737,728.
- Observed family cohorts with full 730-day follow-up: 7,076,216.
- Families at two or more filing authorities during follow-up: 10.6%.
- Top filing authority: CN (6,132,148 qualifying applications).

## Interpretation limits

- The DiD coefficient is **exploratory**, not an identified causal AlphaFold effect.
- The placebo test CSV and pre-trend test CSV must be inspected; tests are not proof of parallel trends.
- ALL excluding CN is a *filing-office* restriction, not an applicant-nationality restriction.
- AIPat scoring covers only already-scored local abstracts; no imputation was performed.
- Geographic breadth is a lower bound observed within six selected fields, the filing window, and 730-day follow-up.
- Historical applicant inventor-size categories were not reconstructed.

## Files

- 03_three_scope_six_field_panel.png
- 07_did_three_scope_trends.png
- 08_placebo_coefficients_three_scopes.png
- 14_geographic_dispersion_overall.png
- 02_field_quarter_panel_EP_ALL_ALL_EX_CN.csv
- 04_did_and_pre_period_placebo_results.csv
- 05_pretrend_diagnostics.csv
- 17_six_field_panel_twfe_sensitivity.csv
- 09_geography_authority_rankings.csv
- 11_geography_yearly_hhi.csv
- 12_geography_730day_family_breadth_distribution.csv

## Robustness checks added to this notebook

Five extensions quantify differential score coverage and CN reselection,
worst-case missingness bounds, ALL_NON_CN_FIRST and common-scored-family comparisons,
binned dynamic leads/lags and analysis windows, alternative score thresholds/continuous scores,
and fixed CN-first/non-CN-first scoring composition.
See **42_offline_robustness_audit.md** for actual expanded estimates, and CSVs 19–41.
The new robustness checks still use **zero additional PATSTAT queries**.
