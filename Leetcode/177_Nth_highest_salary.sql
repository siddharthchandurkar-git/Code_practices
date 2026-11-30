CREATE FUNCTION getNthHighestSalary(@N INT) RETURNS INT AS
BEGIN
    RETURN (
        /* Write your T-SQL query statement below. */
        select max(salary)
        from(
            select salary,
            dense_rank()over(order by salary desc) as rnk
            from employee) ranked
         where rnk = @N
        

    );
END
