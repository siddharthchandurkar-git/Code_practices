--1. using dense_rank() windowfunction and subquery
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


--2.Using limit and offset
CREATE FUNCTION getNthHighestSalary(N INT) RETURNS INT
BEGIN
    set n = n-1;
  RETURN (
      # Write your MySQL query statement below.
        select distinct salary
        from employee
        order by salary desc
        Limit 1 offset n
  );
END
