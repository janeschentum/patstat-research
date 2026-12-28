# Offline robustness audit — filing scopes, AlphaFold, and AIPat missingness

Only the already-extracted local membership checkpoints and saved AIPat scores were used.
No PATSTAT/BigQuery query, model inference, download, or imputation occurred.

## Main and alternative China-scope estimates

| Scope | Quarterly-gap change (pp) | HAC 95% CI | Approximate p |
|---|---:|---:|---:|
| EP | +0.133 | [-0.496, +0.762] | 0.678 |
| ALL | +0.034 | [-0.060, +0.129] | 0.48 |
| ALL_EX_CN | +0.429 | [+0.193, +0.665] | 0.000369 |
| ALL_NON_CN_FIRST | +0.423 | [+0.185, +0.662] | 0.000511 |
| ALL_MATCHED_SCORED | +0.432 | [+0.195, +0.669] | 0.000352 |
| ALL_EX_CN_MATCHED_SCORED | +0.429 | [+0.193, +0.665] | 0.000369 |

`ALL_NON_CN_FIRST` excludes CN-first **families**, not just CN applications.
Common-scored-family sensitivity conditions on score availability in both scopes; it does not solve missing-not-at-random selection.

## Pre/post score coverage (percent of eligible families)

| Scope | Field | Phase | Families | Scored | Coverage |
|---|---|---|---:|---:|---:|
| ALL | biotechnology | post_2021Q4_to_2022Q3 | 73,706 | 71,187 | 96.6% |
| ALL | biotechnology | post_2022Q4_to_2024Q4 | 185,151 | 179,134 | 96.8% |
| ALL | biotechnology | pre_2018Q1_to_2021Q2 | 227,577 | 217,446 | 95.5% |
| ALL | biotechnology | transition_2021Q3_excluded | 17,409 | 16,941 | 97.3% |
| ALL | semiconductors | post_2021Q4_to_2022Q3 | 88,869 | 85,512 | 96.2% |
| ALL | semiconductors | post_2022Q4_to_2024Q4 | 217,512 | 200,054 | 92.0% |
| ALL | semiconductors | pre_2018Q1_to_2021Q2 | 303,387 | 291,591 | 96.1% |
| ALL | semiconductors | transition_2021Q3_excluded | 21,214 | 20,570 | 97.0% |
| ALL_EX_CN | biotechnology | post_2021Q4_to_2022Q3 | 25,920 | 21,878 | 84.4% |
| ALL_EX_CN | biotechnology | post_2022Q4_to_2024Q4 | 55,331 | 45,001 | 81.3% |
| ALL_EX_CN | biotechnology | pre_2018Q1_to_2021Q2 | 98,711 | 85,128 | 86.2% |
| ALL_EX_CN | biotechnology | transition_2021Q3_excluded | 6,305 | 5,446 | 86.4% |
| ALL_EX_CN | semiconductors | post_2021Q4_to_2022Q3 | 45,692 | 38,430 | 84.1% |
| ALL_EX_CN | semiconductors | post_2022Q4_to_2024Q4 | 98,257 | 73,015 | 74.3% |
| ALL_EX_CN | semiconductors | pre_2018Q1_to_2021Q2 | 188,899 | 164,393 | 87.0% |
| ALL_EX_CN | semiconductors | transition_2021Q3_excluded | 11,754 | 9,778 | 83.2% |
| ALL_NON_CN_FIRST | biotechnology | post_2021Q4_to_2022Q3 | 24,074 | 21,797 | 90.5% |
| ALL_NON_CN_FIRST | biotechnology | post_2022Q4_to_2024Q4 | 50,567 | 44,881 | 88.8% |
| ALL_NON_CN_FIRST | biotechnology | pre_2018Q1_to_2021Q2 | 94,976 | 84,913 | 89.4% |
| ALL_NON_CN_FIRST | biotechnology | transition_2021Q3_excluded | 5,900 | 5,432 | 92.1% |
| ALL_NON_CN_FIRST | semiconductors | post_2021Q4_to_2022Q3 | 41,196 | 38,129 | 92.6% |
| ALL_NON_CN_FIRST | semiconductors | post_2022Q4_to_2024Q4 | 89,563 | 72,629 | 81.1% |
| ALL_NON_CN_FIRST | semiconductors | pre_2018Q1_to_2021Q2 | 175,617 | 163,864 | 93.3% |
| ALL_NON_CN_FIRST | semiconductors | transition_2021Q3_excluded | 10,355 | 9,712 | 93.8% |
| EP | biotechnology | post_2021Q4_to_2022Q3 | 9,976 | 9,900 | 99.2% |
| EP | biotechnology | post_2022Q4_to_2024Q4 | 19,089 | 18,931 | 99.2% |
| EP | biotechnology | pre_2018Q1_to_2021Q2 | 29,939 | 29,681 | 99.1% |
| EP | biotechnology | transition_2021Q3_excluded | 2,259 | 2,240 | 99.2% |
| EP | semiconductors | post_2021Q4_to_2022Q3 | 5,803 | 5,590 | 96.3% |
| EP | semiconductors | post_2022Q4_to_2024Q4 | 10,473 | 10,002 | 95.5% |
| EP | semiconductors | pre_2018Q1_to_2021Q2 | 18,710 | 17,877 | 95.5% |
| EP | semiconductors | transition_2021Q3_excluded | 1,605 | 1,549 | 96.5% |

Replacement representative coverage is reported separately by field/phase in CSV 21.

## Missing-data bounds (not 95% confidence intervals)

| Scope | Lower bound (pp) | Upper bound (pp) | Includes zero? |
|---|---:|---:|---|
| EP | -5.15 | +5.43 | Yes |
| ALL | -10.93 | +7.16 | Yes |
| ALL_EX_CN | -36.21 | +31.39 | Yes |
| ALL_NON_CN_FIRST | -25.51 | +17.98 | Yes |

## Binned event-time joint pre-lead checks

| Scope | Pre-leads Wald χ² (2 df) | Approx. p-value |
|---|---:|---:|
| EP | 20.067 | 4.39e-05 |
| ALL | 7.143 | 0.0281 |
| ALL_EX_CN | 2.375 | 0.305 |
| ALL_NON_CN_FIRST | 2.657 | 0.265 |
| ALL_MATCHED_SCORED | 2.478 | 0.29 |
| ALL_EX_CN_MATCHED_SCORED | 2.375 | 0.305 |

## Alternate pre/post window sensitivity

| Scope | Window | DiD (pp) | HAC 95% CI |
|---|---|---:|---:|
| EP | full_to_2024Q4 | +0.133 | [-0.496, +0.762] |
| EP | post_to_2022Q3 | -0.391 | [-0.803, +0.021] |
| EP | post_to_2023Q4 | -0.161 | [-0.569, +0.248] |
| EP | pre_start_2019Q1 | +0.292 | [-0.313, +0.897] |
| EP | pre_start_2020Q1 | +0.165 | [-0.429, +0.758] |
| EP | omit_ChatGPT_quarter | +0.131 | [-0.549, +0.812] |
| EP | omit_alpha_Q2_and_Q3 | +0.170 | [-0.454, +0.793] |
| ALL | full_to_2024Q4 | +0.034 | [-0.060, +0.129] |
| ALL | post_to_2022Q3 | +0.119 | [+0.034, +0.204] |
| ALL | post_to_2023Q4 | +0.066 | [-0.035, +0.167] |
| ALL | pre_start_2019Q1 | +0.086 | [+0.008, +0.165] |
| ALL | pre_start_2020Q1 | +0.026 | [-0.096, +0.149] |
| ALL | omit_ChatGPT_quarter | +0.046 | [-0.053, +0.144] |
| ALL | omit_alpha_Q2_and_Q3 | +0.039 | [-0.070, +0.149] |
| ALL_EX_CN | full_to_2024Q4 | +0.429 | [+0.193, +0.665] |
| ALL_EX_CN | post_to_2022Q3 | +0.324 | [+0.136, +0.512] |
| ALL_EX_CN | post_to_2023Q4 | +0.361 | [+0.150, +0.573] |
| ALL_EX_CN | pre_start_2019Q1 | +0.462 | [+0.152, +0.771] |
| ALL_EX_CN | pre_start_2020Q1 | +0.301 | [+0.054, +0.548] |
| ALL_EX_CN | omit_ChatGPT_quarter | +0.449 | [+0.210, +0.689] |
| ALL_EX_CN | omit_alpha_Q2_and_Q3 | +0.440 | [+0.203, +0.677] |
| ALL_NON_CN_FIRST | full_to_2024Q4 | +0.423 | [+0.185, +0.662] |
| ALL_NON_CN_FIRST | post_to_2022Q3 | +0.315 | [+0.120, +0.509] |
| ALL_NON_CN_FIRST | post_to_2023Q4 | +0.357 | [+0.139, +0.575] |
| ALL_NON_CN_FIRST | pre_start_2019Q1 | +0.453 | [+0.141, +0.764] |
| ALL_NON_CN_FIRST | pre_start_2020Q1 | +0.292 | [+0.045, +0.539] |
| ALL_NON_CN_FIRST | omit_ChatGPT_quarter | +0.444 | [+0.202, +0.687] |
| ALL_NON_CN_FIRST | omit_alpha_Q2_and_Q3 | +0.435 | [+0.196, +0.674] |

## AIPat threshold sensitivity

Binary outcomes: percent classified at ≥0.30 / ≥0.50 / ≥0.70.
Continuous outcome: 100 × mean original model probability (scaled score points).

| Scope | Definition | Gap change | 95% HAC CI |
|---|---|---:|---:|
| EP | share_ge_0.30 | +0.047 | [-0.631, +0.725] |
| ALL | share_ge_0.30 | -0.010 | [-0.167, +0.148] |
| ALL_EX_CN | share_ge_0.30 | +0.364 | [+0.180, +0.548] |
| ALL_NON_CN_FIRST | share_ge_0.30 | +0.358 | [+0.172, +0.543] |
| EP | share_ge_0.50 | +0.133 | [-0.496, +0.762] |
| ALL | share_ge_0.50 | +0.034 | [-0.060, +0.129] |
| ALL_EX_CN | share_ge_0.50 | +0.429 | [+0.193, +0.665] |
| ALL_NON_CN_FIRST | share_ge_0.50 | +0.423 | [+0.185, +0.662] |
| EP | share_ge_0.70 | +0.259 | [-0.306, +0.825] |
| ALL | share_ge_0.70 | +0.039 | [-0.011, +0.089] |
| ALL_EX_CN | share_ge_0.70 | +0.422 | [+0.221, +0.622] |
| ALL_NON_CN_FIRST | share_ge_0.70 | +0.419 | [+0.217, +0.620] |
| EP | mean_probability_times_100 | +0.133 | [-0.446, +0.711] |
| ALL | mean_probability_times_100 | +0.017 | [-0.075, +0.109] |
| ALL_EX_CN | mean_probability_times_100 | +0.375 | [+0.199, +0.552] |
| ALL_NON_CN_FIRST | mean_probability_times_100 | +0.370 | [+0.192, +0.548] |

## Geographic-composition standardization

Hold each field’s PRE-AlphaFold **scored-family** CN-first share constant across quarters.
This operates on original ALL representatives; it is not equivalent to reselecting non-CN filings.

| Scope | Gap change (pp) | 95% HAC CI |
|---|---:|---:|
| ALL_CN_MIX_FIXED | +0.266 | [+0.183, +0.350] |
| ALL | +0.034 | [-0.060, +0.129] |

## Interpretation and reliability

- Full source-level scores/records remain on the EPO TIP filesystem; this notebook only reads cached local files.
- The pre/post DiD is an observational field-specific gap change; neither AlphaFold adoption nor affected treatment status was measured.
- Different scopes use correlated, nested DOCDB family sets, so effects are not independent.
- Worst-case missingness bounds can be wide, and a scoring-coverage warning is not a correction.
- The binned event study is descriptive with HAC uncertainty, not a fully saturated quarterly event study.
- China indicates PATSTAT filing authority CN, **not** applicant residence or citizenship.
- Original field and filing quarter can change when CN applications are excluded and a new representative is selected.
- All-quarter results stop at the stated 2024Q4 publication-maturity proxy.
- No new PATSTAT queries are necessary for any of these checks.

## New output files

19–24: coverage, replacements, extreme missingness bounds, and coverage plot.
25–28: alternate China scope, matched-scored-family results, and comparative gap plot.
29–32: binned event-time, pre-lead joint tests, windows, and event-time plot.
33–36: threshold and continuous AIPat sensitivities.
37–41: CN-first geographic composition and fixed-mix decomposition.
