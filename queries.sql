-- 1. National rate against the benchmark, by year
SELECT period, cases, ROUND(rate,2) AS rate, target, status
FROM v_status WHERE unit_type='National' AND case_type='All' ORDER BY start_year;
-- 2. States and territories, latest year
SELECT unit, cases, ROUND(rate,2) AS rate, variance, status
FROM v_status WHERE unit_type='State' AND case_type='All'
  AND start_year=(SELECT MAX(start_year) FROM performance) ORDER BY rate DESC;
-- 3. Hospitals over benchmark, latest year
SELECT unit, state, cases, ROUND(rate,2) AS rate, variance, caution_flag
FROM v_status WHERE unit_type='Hospital' AND case_type='All' AND status='Over benchmark'
  AND start_year=(SELECT MAX(start_year) FROM performance) ORDER BY rate DESC;
-- 4. ACT hospitals: change from the previous year
SELECT unit, period, cases, ROUND(rate,2) AS rate,
  ROUND(rate - LAG(rate) OVER (PARTITION BY unit ORDER BY start_year),2) AS change
FROM v_status WHERE unit_type='Hospital' AND state='ACT' AND case_type='All' AND start_year>=2020
ORDER BY unit, start_year;
-- 5. Data quality: share of hospital rates not published, by year
SELECT period, COUNT(*) AS hospitals, SUM(rate IS NULL) AS not_published,
  ROUND(100.0*SUM(rate IS NULL)/COUNT(*),1) AS pct_not_published
FROM v_status WHERE unit_type='Hospital' AND case_type='All' GROUP BY period ORDER BY period;
