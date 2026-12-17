/* Write your T-SQL query statement below */
select user_id,count(distinct prompt) as prompt_count,
round(avg(cast(tokens as decimal(10,2))),2) as avg_tokens
from prompts
group by user_id having count(distinct prompt) >= 3 and max(tokens) > avg(tokens)
order by avg_tokens desc, user_id asc
