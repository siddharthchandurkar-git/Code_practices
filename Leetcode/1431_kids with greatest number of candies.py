class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
       maxcandy = max(candies)
       res = []

       for c in candies:
        if c + extraCandies >= maxcandy:
            res.append(True)
        else:
            res.append(False)
       return res
