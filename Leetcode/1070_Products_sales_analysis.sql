/* Write your T-SQL query statement below */
with cte as(select sale_id,product_id,year,
min(year) over(partition by product_id) as first_year,
quantity,price from sales)
select product_id,first_year,quantity,price from cte
where year = first_year
