SELECT appln_id, appln_abstract, appln_abstract_lg FROM tls203_appln_abstr WHERE appln_id IN (123456) AND appln_abstract_lg = 'en';
SELECT appln_id, appln_title, appln_title_lg FROM tls202_appln_title WHERE appln_id IN (123456) AND appln_title_lg = 'en';
-- Replace example ID with batches from 04_unresolved_text_fields.csv; export canonical columns.
