/* Write your T-SQL query statement below */
select distinct a.num as ConsecutiveNums from
logs a join logs b
on a.id+1= b.id 
join logs c
on a.id+2 = c.id
where (a.num=b.num) and (a.num=c.num);
