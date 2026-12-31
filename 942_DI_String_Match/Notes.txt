class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        stack = []
        res = []
        for i in range(len(s) + 1):
            stack.append(i)
            if i == len(s) or s[i] == "I":
                while stack:
                    res.append(stack.pop())
        return res
"""
class Solution:
    def diStringMatch(self, s: str) -> list[int]:
        low, high = 0, len(s)
        res = []

        for ch in s:
            if ch == 'I':
                res.append(low)
                low += 1
            else:
                res.append(high)
                high -= 1

        res.append(low)
        return res
"""