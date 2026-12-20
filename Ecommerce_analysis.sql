create database Ecom;
use Ecom;

Select * from sales;

# Count total orders
select count(order_id)as total_orders from sales;

# Find unique customers
select count(distinct customer_id)as unique_customers from sales;

# Calculate total revenue
select round(sum(revenue),2) as Total_Revenue from sales;

# Find average order value
select round(avg(revenue),2)as avg_ordervalue from sales;

# Find highest revenue order
select max(revenue)as Highest_revenue from sales;

# Find orders with discounts above 10%
select * from sales
where revenue > 0.10;

# Revenue by product category
select product_category , round(sum(revenue),2)as total_revenue
from sales
group by product_category
order by total_revenue desc;

# Orders by region
select region , count(order_id) as number_of_orders
from sales
group by region
order by number_of_orders desc;

# Revenue by payment method
select payment_method , round(sum(revenue),2) as total_revenue
from sales
group by payment_method 
order by total_revenue desc;

# Average delivery days by region
select region , round(avg(delivery_days),2) as Avg_delivery_days
from sales
group by region
order by Avg_delivery_days desc;

# Monthly revenue
select month , round(sum(revenue),2) as total_revenue 
from sales 
group by month
order by total_revenue
desc;

-- Top 5 customers by revenue
select  distinct customer_id , round(sum(revenue),2) as total_revenue 
from sales
group by customer_id
order by total_revenue
desc limit 5;

-- Categories with revenue above 100,000
select product_category , round(sum(revenue),2)as total_revenue
from sales
group by product_category
having total_revenue > 100000;

-- Revenue contribution by product category (%)
select product_category , round(sum(revenue),2)as total_revenue,
(sum(revenue) / (select round(sum(revenue),2) from sales))* 100 as revenue_percntage
from sales 
group by product_category ;


-- Report --
-- overall 5000 orders
--  979 unique customers 
-- 2737516.33 overall revenue 
-- 547.5 avg revenue
-- 4241.14 highest revenue
-- Electronics have Highest revenue 1659952.16
-- Beauty products have lowest revenue 746065.62
-- North region has highest number of orders 1523
-- we received 1434564.16 amount from card method and from these we can understand most of the customers prefer card
-- south avg delivery day is 7 from other region 6 or less than 6
-- December month has highest revenue 390787.21
-- Top 3 months based on revenue is Dec,Nov,May
-- top 5 customers with total revenue 
-- 1435	27567.33
-- 2192	25309.68
-- 2022	21009.1
-- 1730	19730.09
-- 1458	18539.28

-- 4 categories have revenue above 1 lakh
-- Electronics have 60.63 percentage of revenue in product category 