class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        cp = "" # empty string initialise
        for i in range(len(strs[0])):
            for s in strs:
                if i == len(s) or s[i] != strs[0][i]:
                    return cp
            cp += strs[0][i]
        return cp
