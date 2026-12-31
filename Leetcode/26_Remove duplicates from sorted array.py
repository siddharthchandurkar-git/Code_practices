class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
       k = 1 # since first element will be unique itself
       for i in range(1,len(nums)):
            if nums[i] != nums[i-1]: #since we are starting index from 1 itself, compare the value with previous one
                nums[k] = nums[i]
                k += 1
       return k
        
