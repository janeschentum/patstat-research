-- Run independently on the same PATSTAT release; export as membership_counts.csv
WITH eligible AS (
 SELECT DISTINCT a.appln_id, a.docdb_family_id, a.appln_filing_date,
   COALESCE(NULLIF(UPPER(LTRIM(RTRIM(a.appln_auth))),''),'UNKNOWN') AS appln_auth,
   t.techn_field_nr AS wipo_code
 FROM tls201_appln a JOIN tls230_appln_techn_field t ON a.appln_id=t.appln_id
 WHERE a.docdb_family_id > 0 AND t.techn_field_nr IN (15,8,16,1,27,35)
   AND a.appln_filing_date >= '2018-01-01' AND a.appln_filing_date < '2026-09-10'
)
SELECT YEAR(appln_filing_date) AS filing_year, wipo_code, appln_auth,
 COUNT(DISTINCT appln_id) AS n_applications, COUNT(DISTINCT docdb_family_id) AS n_families
FROM eligible GROUP BY YEAR(appln_filing_date), wipo_code, appln_auth;
