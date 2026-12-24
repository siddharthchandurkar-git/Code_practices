class Solution:
    def firstUniqChar(self, s: str) -> int:
        
        for n in s:
            if s.count(n) ==1:
                return s.index(n)
            
        return -1
##########################################
## with o(n) time complexity
class Solution:
    def firstUniqChar(self, s: str) -> int:
        dict = {}

        for char in s:
            dict[char] = dict.get(char,0) + 1

        for i, char in enumerate(s):
            if dict[char] == 1:
                return i
        
        return -1
        
