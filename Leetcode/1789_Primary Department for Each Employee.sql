# Write your MySQL query statement below
select employee_id, department_id
from(
    select employee_id,department_id,primary_flag,
    count(*) over(partition by employee_id) as d_count
    from employee
)t
where primary_flag = 'Y' or d_count = 1;
