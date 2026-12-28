# Z7 repo-bound corrections — run report
Mode: REAL INPUTS
Configured cutoff: 2026-09-09 (not itself proof of edition or completeness).

## COMPUTED
- Primary family-quarter counts: 672 saved disjoint scope-field-quarter cells; original application x field membership was not reconstructed.
- Office-specific score coverage: Counted explicit reported scored/family denominators; zero coverage does not establish provider exclusion.
- Full-history definition sensitivity: Validated archived history panel counts for common regression specification; does not independently reconstruct membership.
- 01 family and maturity audit (repo-bound): See exported tables; computation is not proof of completeness or identification.
- 01 EP representative reconciliation: See exported tables; computation is not proof of completeness or identification.
- 03 harmonized benchmark & diffusion: See exported tables; computation is not proof of completeness or identification.
- Buffered breadth / HHI trends: Re-estimated from named existing quarterly measures; prior weighting preserved, unknown weighting labeled; no raw lifetime-size claim.
- 04 family breadth / HHI (repo-bound): See exported tables; computation is not proof of completeness or identification.
- Prior-design novelty endpoint changes: 71 paired scope/field/threshold comparisons; does not establish harmonized reference size.
- PaECTER microdata and common reference novelty: Same scoped cohort keys checked against draft biotech counts; fixed-size repeated references where supported.
- 06 semantic direction and novelty (repo-bound): See exported tables; computation is not proof of completeness or identification.
- 07 Z6 protein-level corrections: See exported tables; computation is not proof of completeness or identification.
- Previously executed Z6 validation status: See exported tables; computation is not proof of completeness or identification.

## CHECKED
- Primary quarterly source: thesis_storyline_new_repo/01_field_quarter_scopes.csv; 672 unique cells; actual source values read, no raw membership inference
- Recovered PaECTER scope ALL: Exact draft biotech count 9424, unique scoped family keys and matched vector IDs
- Recovered PaECTER scope EP: Exact draft biotech count 2156, unique scoped family keys and matched vector IDs
- PaECTER vector bounds: 138853/138853 scoped rows have in-bounds indices; vectors read via memory map
- Z6 point replication: 9/9 selected point coefficients agree; see prior full validation for 114 coefficients

## REUSED
- Existing family/maturity/China audits: 14 archived tables, separated from new estimates; source edition not independently proven
- Prior family breadth / geography evidence: 8 existing tables separated from new estimates.

## REVIEW
- EP representative population: Prior EP file differs from primary panel; size and maturity outputs use this prior cohort, not claimed as population-wide.
- EP publication-date subset: all_family_applications.csv.gz: missing ['publication_date']; headers ['docdb_family_id', 'appln_id', 'appln_filing_date', 'appln_auth']
- Saved semantic source thesis_storyline_paecter/15_confidence_intervals/01_paecter_quarterly_confidence_intervals.csv: Unrecognized semantic field/quarter
- Saved semantic source thesis_storyline_paecter/07_convergence_dispersion.csv: Unrecognized semantic field/quarter
- Saved semantic source thesis_storyline_paecter/12_portfolio_centroid_similarity.csv: thesis_storyline_paecter/12_portfolio_centroid_similarity.csv: missing scope/field/quarter/n (headers ['scope', 'year', 'dimension', 'group_a', 'group_b', 'n_a', 'n_b', 'centroid_similarity'])
- PaECTER metadata candidate thesis_storyline_paecter/06_embedding_index.csv: thesis_storyline_paecter/06_embedding_index.csv: missing ['docdb_family_id', 'field', 'scope', 'score']; headers ['appln_id', 'key', 'vector_row', 'n_tokens', 'status']
- PaECTER metadata candidate thesis_storyline_paecter/01_requested_text_ids.csv: thesis_storyline_paecter/01_requested_text_ids.csv: missing ['docdb_family_id', 'field', 'scope', 'score']; headers ['appln_id']
- PaECTER metadata candidate thesis_storyline_paecter/05_text_status_by_application.csv: thesis_storyline_paecter/05_text_status_by_application.csv: missing ['docdb_family_id', 'field', 'scope', 'score']; headers ['appln_id', 'status', 'usable', 'title_lookup_unresolved']
- Z6 WIPO mapping: Assignment taken from prior ALL representative export; unmatched families remain unknown and mapped biotech subset is selection-sensitive.

## BLOCKED
- PATSTAT edition: No independently documented PATSTAT edition/extraction date supplied. Configured cutoff is not release verification.
- Application-level priority and reselection: Inventory contains scoped representative and full-family history files, but no verified original application × WIPO membership. Reuse earlier audits instead of pretending representatives are members.
- EP observed publication maturity: Neither EP representative file nor full history contains a recognized publication date.
- Independent full-history row recomputation: Disabled by configuration to limit RAM. Existing prior full-history audits and panels are reused; change flag only if needed.
- OECD historical pretrends: Original monthly group counts not supplied. Archived results separated from new WIPO estimates.
- Independent classifier: Need application representatives and independently produced scores.
- PaECTER EX-CN common cohort: No independently recovered EX-CN representative metadata; retain saved EX-CN semantic contrast instead.
- Non-AI comparison: Source text cohort selected at AIPat ≥0.30; genuinely non-AI reference coverage remains incomplete.
- Public-date novelty reference: No aligned earlier publication dates in scoped metadata.
- Independent archive completeness: Need official historical week catalogue; internal 205/205 is not completeness.
- Historical UniProt cohort: No dated historical reviewed canonical sequence snapshot, so retrospective saturation remains.
- PDB provenance: No independently sourced pre-2021 accession mapping.
- Fragment matching: Need separately computed validated fragment matches; exact exported pairs cannot recover them.
- Raw listing-size sensitivity: Removal above uses matched protein counts per family, not true raw sequence counts; need listing-level exports for raw audit.
- Raw archive replication: Existing bundle excludes raw archives; no independent parser replication or recovered missing weeks. No redownload attempted.

## ERROR
- 05 EP-only applicant footprint (repo-bound): ValueError: Unrecognized size categories: <StringArray>
[  'large_11plus_prior_inventors',             'history_incomplete',
 'medium_4_to_10_prior_inventors',      'no_observed_prior_history',
   'small_1_to_3_prior_inventors']
Length: 5, dtype: string

## Thesis use
Only cite tables matching the relevant data universe and estimator. A completed notebook is not a causal identification result. Inspect ERROR, BLOCKED and REVIEW before editing Chapter 3. Use current-run artifact list; delete or archive earlier outputs separately only if desired.

## Important distinction
WIPO ALL is worldwide qualifying filings; Z6 EP_WO_UNION is the union of EP and WO sequence listings, not worldwide. Filing office is not applicant or inventor nationality. Technical AI scores do not measure drafting or R&D adoption. DOCDB families approximate technical inventions, not a count of unique ideas. The 2022 ST.26 transition concerns filing dates; publication timing and large listings can affect observed data.

## Reporting choices
HAC(4) nominal normal-theory intervals use identical controls across new comparisons; the log normalized-count contrast is not identical to the earlier mixture of log counts and index points. Holm/BH adjustments are explicit in output tables. Do not mix results from differing specifications. No-coverage offices are unresolved until score-source and linkage coverage are verified.