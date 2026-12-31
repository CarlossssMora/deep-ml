-- Duplicated (email, signup_date) keys
SELECT email, 
signup_date, 
COUNT(*) AS copies, 
(copies - 1) AS extra_rows
FROM signups
GROUP BY email, signup_date
HAVING COUNT(*) >= 2;