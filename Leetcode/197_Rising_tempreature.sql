select a.Id from weather a
cross join weather b
where datediff(day,b.recorddate,a.recorddate) = 1
and a.temperature > b.temperature
