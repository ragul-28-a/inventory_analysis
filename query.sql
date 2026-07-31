USE mydb;


SELECT * FROM stores;


SELECT * FROM products;


SELECT * FROM sales;


SELECT * FROM inventory;


SELECT * FROM demand_forecast;


SELECT * FROM market_conditions;


SELECT COUNT(*) AS Total_Stores
FROM stores;


SELECT COUNT(*) AS Total_Products
FROM products;


SELECT COUNT(*) AS Total_Sales
FROM sales;


SELECT COUNT(*) AS Total_Inventory
FROM inventory;

-- AGGREGATE FUNCTIONS
SELECT SUM(Units_Sold) AS Total_Units_Sold
FROM sales;

SELECT AVG(Price) AS Average_Price
FROM sales;


SELECT MAX(Price) AS Highest_Price
FROM sales;


SELECT MIN(Price) AS Lowest_Price
FROM sales;


SELECT AVG(Discount) AS Average_Discount
FROM sales;

-- JOINS
SELECT
s.Sale_ID,
s.Date,
p.Category,
s.Units_Sold,
s.Price
FROM sales s
JOIN products p
ON s.Product_ID=p.Product_ID;

SELECT
s.Sale_ID,
st.Region,
s.Units_Sold,
s.Price
FROM sales s
JOIN stores st
ON s.Store_ID=st.Store_ID;


SELECT
s.Sale_ID,
st.Region,
p.Category,
s.Units_Sold,
s.Price
FROM sales s
JOIN stores st
ON s.Store_ID=st.Store_ID
JOIN products p
ON s.Product_ID=p.Product_ID;

-- GROUP BY
SELECT
st.Region,
SUM(s.Units_Sold) AS Total_Sales
FROM sales s
JOIN stores st
ON s.Store_ID=st.Store_ID
GROUP BY st.Region;

SELECT
p.Category,
SUM(s.Units_Sold) Total_Sales
FROM sales s
JOIN products p
ON s.Product_ID=p.Product_ID
GROUP BY p.Category;

SELECT
p.Category,
AVG(s.Price)
FROM sales s
JOIN products p
ON s.Product_ID=p.Product_ID
GROUP BY p.Category;

-- ORDER BY
SELECT *
FROM sales
ORDER BY Price DESC
LIMIT 10;


SELECT *
FROM sales
ORDER BY Price
LIMIT 10;

-- INVENTORY ANALYSIS
SELECT *
FROM inventory
ORDER BY Inventory_Level DESC
LIMIT 10;

SELECT *
FROM inventory
ORDER BY Inventory_Level
LIMIT 10;

-- REVENUE
SELECT
SUM(Units_Sold*Price) AS Revenue
FROM sales;

SELECT
p.Category,
SUM(s.Units_Sold*s.Price) Revenue
FROM sales s
JOIN products p
ON s.Product_ID=p.Product_ID
GROUP BY p.Category;

SELECT
st.Region,
SUM(s.Units_Sold*s.Price) Revenue
FROM sales s
JOIN stores st
ON s.Store_ID=st.Store_ID
GROUP BY st.Region;

-- DEMAND FORECAST
SELECT *
FROM demand_forecast
ORDER BY Demand_Forecast DESC
LIMIT 10;


SELECT AVG(Demand_Forecast)
FROM demand_forecast;

-- SUBQUERIES
SELECT *
FROM sales
WHERE Price>(
SELECT AVG(Price)
FROM sales);

SELECT *
FROM sales
WHERE Units_Sold>(
SELECT AVG(Units_Sold)
FROM sales);

-- CASE
Sale_ID,
Discount,
CASE
WHEN Discount>=20 THEN 'High'
WHEN Discount>=10 THEN 'Medium'
ELSE 'Low'
END Discount_Level
FROM sales;

-- DATE FUNCTIONS
SELECT
YEAR(Date),
SUM(Units_Sold)
FROM sales
GROUP BY YEAR(Date);

SELECT
MONTH(Date),
SUM(Units_Sold)
FROM sales
GROUP BY MONTH(Date);

-- WINDOW FUNCTIONS

SELECT
Product_ID,
SUM(Units_Sold) Total,
RANK() OVER(
ORDER BY SUM(Units_Sold) DESC
) Ranking
FROM sales
GROUP BY Product_ID;


SELECT
Product_ID,
SUM(Units_Sold),
DENSE_RANK() OVER(
ORDER BY SUM(Units_Sold) DESC
)
FROM sales
GROUP BY Product_ID;

-- CTE
WITH Revenue AS
(
SELECT
Product_ID,
SUM(Units_Sold*Price) Revenue
FROM sales
GROUP BY Product_ID
)

SELECT *
FROM Revenue
ORDER BY Revenue DESC;

-- HAVING
SELECT
Product_ID,
SUM(Units_Sold)
FROM sales
GROUP BY Product_ID
HAVING SUM(Units_Sold)>100000;

-- TOP PRODUCTS
SELECT
Product_ID,
SUM(Units_Sold) TotalSold
FROM sales
GROUP BY Product_ID
ORDER BY TotalSold DESC
LIMIT 10;

-- TOP STORES
SELECT
Store_ID,
SUM(Units_Sold)
FROM sales
GROUP BY Store_ID
ORDER BY SUM(Units_Sold) DESC;

-- INVENTORY VS SALES
SELECT
i.Store_ID,
i.Product_ID,
AVG(i.Inventory_Level),
SUM(s.Units_Sold)
FROM inventory i
JOIN sales s
ON i.Store_ID=s.Store_ID
AND i.Product_ID=s.Product_ID
GROUP BY i.Store_ID,i.Product_ID;

-- WEATHER IMPACT
SELECT
m.Weather_Condition,
AVG(f.Demand_Forecast)
FROM market_conditions m
JOIN demand_forecast f
ON m.Date=f.Date
GROUP BY m.Weather_Condition;

-- SEASONAL SALES
SELECT
m.Seasonality,
SUM(s.Units_Sold)
FROM sales s
JOIN market_conditions m
ON s.Date=m.Date
GROUP BY m.Seasonality;

-- TOP REVENUE PRODUCTS
SELECT
Product_ID,
SUM(Units_Sold*Price) Revenue
FROM sales
GROUP BY Product_ID
ORDER BY Revenue DESC
LIMIT 10;

-- LOW STOCK PRODUCTS
SELECT *
FROM inventory
WHERE Inventory_Level<100;

-- HIGH DEMAND PRODUCTS
SELECT *
FROM demand_forecast
WHERE Demand_Forecast>300;

-- REVENUE TREND
SELECT
Date,
SUM(Units_Sold*Price) Revenue
FROM sales
GROUP BY Date
ORDER BY Date;

