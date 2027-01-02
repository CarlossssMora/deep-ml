-- Per-department bonus summary
SELECT COALESCE(department, 'Unassigned'),
COUNT(*) AS headcount,
COUNT(bonus) AS with_bonus,
AVG(bonus) AS avg_bonus_recorded,
AVG(COALESCE(bonus, 0)) AS avg_bonus_all
FROM employees
GROUP BY department;
