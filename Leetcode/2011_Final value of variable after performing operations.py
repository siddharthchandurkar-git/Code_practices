class Solution:
    def finalValueAfterOperations(self, operations: list[str]) -> int:
        x = 0
        for o in operations:
            if o == "--X" or o == "X--":
                x -= 1
            elif o =="X++" or o == "++X":
                x += 1
            
        return x
