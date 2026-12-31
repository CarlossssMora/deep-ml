-- Stores that sold more than the average store
SELECT store_id, city, weekly_sales
FROM stores
WHERE weekly_sales > (SELECT AVG(weekly_sales) FROM stores);