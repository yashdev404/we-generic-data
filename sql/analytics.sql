
-- 1. Total products
SELECT COUNT(*) AS total_products
FROM products;


-- 2. Products by category
SELECT
    product_category,
    COUNT(*) AS total_products
FROM products
GROUP BY product_category
ORDER BY total_products DESC;


-- 3. Average price by brand
SELECT
    product_brand,
    ROUND(AVG(product_price), 2) AS average_price
FROM products
WHERE product_price IS NOT NULL
GROUP BY product_brand
ORDER BY average_price DESC
LIMIT 10;


-- 4. Highest-rated products
SELECT
    product_name,
    product_brand,
    product_rating,
    product_reviews_count
FROM products
WHERE product_rating IS NOT NULL
ORDER BY product_rating DESC, product_reviews_count DESC
LIMIT 10;


-- 5. Products without ratings
SELECT COUNT(*) AS unrated_products
FROM products
WHERE product_rating IS NULL;


-- 6. Price distribution
SELECT
    CASE
        WHEN product_price < 10 THEN 'Under $10'
        WHEN product_price < 25 THEN '$10-$25'
        WHEN product_price < 50 THEN '$25-$50'
        ELSE '$50 and above'
    END AS price_range,
    COUNT(*) AS total_products
FROM products
WHERE product_price IS NOT NULL
GROUP BY price_range
ORDER BY MIN(product_price);
