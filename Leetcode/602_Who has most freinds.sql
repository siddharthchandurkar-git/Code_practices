/* Write your T-SQL query statement below */
select top(1) id, count(*) as num from (
    select requester_id as id from requestaccepted
    union all
    select accepter_id as id from requestaccepted
)t 
group by id
order by num desc
