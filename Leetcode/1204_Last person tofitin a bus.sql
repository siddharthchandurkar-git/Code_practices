/* Write your T-SQL query statement below */
select top 1 person_name from(
select *,
sum(weight) over (order by turn) as cumulative_weight
 from queue) q
 where cumulative_weight <= 1000
 order by cumulative_weight desc
