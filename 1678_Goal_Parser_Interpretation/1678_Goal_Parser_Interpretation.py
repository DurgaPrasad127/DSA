class Solution:
    def interpret(self, command: str) -> str:
        cp = 0
        res = ''
        c = 0
        while c < len(command):
            if command[c] == 'G':
                res += command[c]
                c += 1
            elif command[c] == '(' and command[c+1] == ')':
                res += 'o'
                c += 2
            elif command[c] == '(' and command[c+1] == 'a':
                res += 'al'
                c += 4
        return res