class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        mirror = nums+nums[::-1]
        return mirror
