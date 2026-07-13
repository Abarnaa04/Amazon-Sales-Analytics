-- ==========================================
-- AMAZON PRODUCT ANALYTICS PROJECT
-- SQL ANALYSIS
-- ==========================================

-- 1. Total Products
SELECT COUNT(*) AS Total_Products
FROM amazon_products;

-- 2. Average Rating
SELECT ROUND(AVG(rating),2) AS Average_Rating
FROM amazon_products;

-- 3. Top 10 Highest Rated Products
SELECT product_name, rating
FROM amazon_products
ORDER BY rating DESC
LIMIT 10;

-- 4. Top 10 Most Expensive Products
SELECT product_name, actual_price
FROM amazon_products
ORDER BY actual_price DESC
LIMIT 10;

-- 5. Top 10 Highest Discount Products
SELECT product_name, discount_percentage
FROM amazon_products
ORDER BY discount_percentage DESC
LIMIT 10;

-- 6. Category-wise Product Count
SELECT category,
COUNT(*) AS Total_Products
FROM amazon_products
GROUP BY category
ORDER BY Total_Products DESC;

-- 7. Average Price by Category
SELECT category,
ROUND(AVG(actual_price),2) AS Average_Price
FROM amazon_products
GROUP BY category
ORDER BY Average_Price DESC;

-- 8. Products Rating Above 4.5
SELECT product_name,
rating
FROM amazon_products
WHERE rating >= 4.5
ORDER BY rating DESC;

-- 9. Most Reviewed Products
SELECT product_name,
rating_count
FROM amazon_products
ORDER BY rating_count DESC
LIMIT 10;

-- 10. Products With More Than 50% Discount
SELECT product_name,
discount_percentage
FROM amazon_products
WHERE discount_percentage > 50
ORDER BY discount_percentage DESC;

-- 11. Premium Products
SELECT product_name,
actual_price
FROM amazon_products
WHERE actual_price > 10000
ORDER BY actual_price DESC;

-- 12. Category-wise Average Rating
SELECT category,
ROUND(AVG(rating),2) AS Average_Rating
FROM amazon_products
GROUP BY category
ORDER BY Average_Rating DESC;