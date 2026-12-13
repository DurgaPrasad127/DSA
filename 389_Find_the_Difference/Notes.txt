class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        res = ""
        for ch in t:
            if ch not in s:
                res += ch
            s = s.replace(ch, "", 1)
        return res