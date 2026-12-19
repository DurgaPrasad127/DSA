class Solution:
    def balancedStringSplit(self, s: str) -> int:
        r = l = 0
        res = 0
        for ch in s:
            if r == l:
                res += 1
                r = l = 0
            if ch == "R":
                r += 1
            else:
                l += 1
        return res