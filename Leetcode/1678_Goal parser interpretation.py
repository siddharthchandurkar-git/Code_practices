class Solution:
    def interpret(self, command: str) -> str:
        a = command.replace('()','o')
        b = a.replace('(al)','al')
        return b


# command chaining method
class Solution:
    def interpret(self, command: str) -> str:
        return command.replace('()','o').replace('(al)','al')
