DROP VIEW IF EXISTS v_status;
CREATE VIEW v_status AS
SELECT *,
  CASE WHEN start_year >= 2020 THEN 1.0 ELSE 2.0 END AS target,
  ROUND(rate - CASE WHEN start_year >= 2020 THEN 1.0 ELSE 2.0 END, 2) AS variance,
  CASE
    WHEN rate IS NULL THEN 'Not published'
    WHEN rate <= CASE WHEN start_year >= 2020 THEN 1.0 ELSE 2.0 END THEN 'On benchmark'
    ELSE 'Over benchmark'
  END AS status
FROM performance;
