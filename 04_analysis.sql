.headers on
.mode column

-- Q1. Which areas have the most restaurants?
SELECT location, COUNT(*) AS restaurants
FROM zomato GROUP BY location ORDER BY restaurants DESC LIMIT 10;

-- Q2. Do costlier restaurants get better ratings?
SELECT price_band, COUNT(rate) AS rated_restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato WHERE rate IS NOT NULL
GROUP BY price_band ORDER BY MIN(cost_for_two);

-- Q3. Most popular cuisines (and their average rating)
SELECT main_cuisine, COUNT(*) AS restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato GROUP BY main_cuisine ORDER BY restaurants DESC LIMIT 10;

-- Q4a. Does online ordering change ratings?
SELECT online_order, COUNT(rate) AS rated_restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato WHERE rate IS NOT NULL GROUP BY online_order;

-- Q4b. Does table booking change ratings?
SELECT book_table, COUNT(rate) AS rated_restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato WHERE rate IS NOT NULL GROUP BY book_table;

-- Q5. Which restaurant types are rated highest? (at least 50 rated)
SELECT rest_type, COUNT(rate) AS rated_restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato WHERE rate IS NOT NULL
GROUP BY rest_type HAVING COUNT(rate) >= 50 ORDER BY avg_rating DESC LIMIT 10;

-- Q6. Best-rated areas (at least 50 rated restaurants)
SELECT location, COUNT(rate) AS rated_restaurants, ROUND(AVG(rate),2) AS avg_rating
FROM zomato WHERE rate IS NOT NULL
GROUP BY location HAVING COUNT(rate) >= 50 ORDER BY avg_rating DESC LIMIT 10;
