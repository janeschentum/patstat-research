-- Review exact original universe, edition, schema and filters first.
-- Quantities are large; do not run automatically.
SELECT DISTINCT a.appln_id, a.docdb_family_id, a.appln_auth AS office,
       a.appln_filing_date AS filing_date, a.earliest_publn_date AS publication_date,
       f.techn_field_nr AS field
FROM tls201_appln a
JOIN tls230_appln_techn_field f ON a.appln_id=f.appln_id
WHERE f.techn_field_nr IN (15,8,16,1,27,35)
  AND a.docdb_family_id>0
  AND a.appln_filing_date >= '2018-01-01'
  AND a.appln_filing_date <= '2026-09-09';

WITH selected_families AS (
 SELECT DISTINCT a.docdb_family_id FROM tls201_appln a
 JOIN tls230_appln_techn_field f ON a.appln_id=f.appln_id
 WHERE f.techn_field_nr IN (15,8,16,1,27,35) AND a.docdb_family_id>0
 AND a.appln_filing_date >= '2018-01-01' AND a.appln_filing_date <= '2026-09-09'
)
SELECT a.appln_id, a.docdb_family_id, a.appln_auth AS office,
       a.appln_filing_date AS filing_date, a.earliest_publn_date AS publication_date
FROM tls201_appln a JOIN selected_families s ON a.docdb_family_id=s.docdb_family_id
WHERE a.appln_filing_date <= '2026-09-09';

WITH ep_applicants AS (
 SELECT DISTINCT p.person_id FROM tls207_pers_appln p JOIN tls201_appln a ON a.appln_id=p.appln_id
 JOIN tls230_appln_techn_field f ON a.appln_id=f.appln_id
 WHERE a.appln_auth='EP' AND f.techn_field_nr IN (15,8,16,1,27,35)
 AND p.applt_seq_nr>0 AND a.appln_filing_date >= '2018-01-01'
 AND a.appln_filing_date <= '2026-09-09'
)
SELECT DISTINCT a.appln_id, p.person_id AS applicant_id, i.person_id AS inventor_id,
 a.appln_filing_date AS filing_date
FROM tls207_pers_appln p JOIN ep_applicants t ON p.person_id=t.person_id
 JOIN tls201_appln a ON a.appln_id=p.appln_id
 LEFT JOIN tls207_pers_appln i ON i.appln_id=a.appln_id AND i.invt_seq_nr>0
WHERE p.applt_seq_nr>0 AND a.appln_filing_date <= '2026-09-09';
