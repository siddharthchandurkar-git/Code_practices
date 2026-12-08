class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        alt = 0
        halt = 0

        for c in gain:
            alt += c
            halt = max(halt,alt)
        return halt
