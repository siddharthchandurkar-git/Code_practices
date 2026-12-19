class Solution:
    def romanToInt(self, s: str) -> int:
        rom = {'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
        t = 0

        for i in range(len(s)):
            if i+1 in range(len(s)) and rom[s[i]] < rom [s[i+1]]:
                t -= rom[s[i]]
            else:
                t += rom[s[i]]
        return t
