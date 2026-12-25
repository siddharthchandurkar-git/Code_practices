class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        output = []

        for n in nums:
            count = 0

            for x in nums:
                if x < n:
                    count +=1
            output.append(count)

        return output
