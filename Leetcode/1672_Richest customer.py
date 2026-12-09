#Using Nested Loops
class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest_customer = 0

        for customer in accounts:
            customer_total = 0

            for amount in customer:
                customer_total += amount

            if customer_total > richest_customer:
                richest_customer = customer_total
        return richest_customer  
