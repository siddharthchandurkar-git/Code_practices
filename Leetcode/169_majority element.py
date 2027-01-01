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

# Optimal Solution using boyer - moore counting algorithm
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        candidate = None
        count = 0

        for n in nums:
            if count == 0:
                candidate = n
            
            if n == candidate:
                count += 1
            else:
                count -= 1
        
        return candidate
