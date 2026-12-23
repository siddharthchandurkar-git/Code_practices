/* Write your T-SQL query statement below */
select a.user_id as buyer_id, a.join_date,
count(case
when year(b.order_date)=2019 then 1 end) as orders_in_2019
from users a 
left join orders b
on a.user_id = b.buyer_id
group by a.user_id,a.join_date
