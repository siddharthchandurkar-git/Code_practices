------Approach 1
select id,
case 
    when p_id is null then 'Root'
    when id in (select p_id from tree) then 'Inner'
    else 'Leaf'
    end as type
from Tree



-------Approach 2 using Exists()
select id,
case 
    when p_id is null then 'Root'
    when Exists (select 1 from tree t2 where t2.p_id = t1.id) then 'Inner'
    else 'Leaf'
    end as type
    from  Tree t1
