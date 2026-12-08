/* Write your T-SQL query statement below */

with temp_table as(
select d.name as department,
e.name as employee,
e.salary as salary,
dense_rank() over (partition by d.id order by e.salary desc) as rankings
from employee e
left join department d
on e.departmentid = d.id)

select department, employee,salary from temp_table
where rankings <= 3;
