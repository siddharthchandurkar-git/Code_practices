class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        res = 0
        for j in jewels:
            for s in stones:
                if j == s:
                    res +=1
        return res
