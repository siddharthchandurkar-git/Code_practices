#easy hashmap brute force approach
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majority = len(nums)//2
        freq = {}

        for n in nums:
            if n in freq:
                freq[n] += 1
            else:
                freq[n] = 1

            if freq[n] > majority:
                return n
