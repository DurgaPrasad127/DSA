from collections import Counter
class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        t = Counter(target)
        d = Counter(s)
        res = []
        for ch in t:
            res.append(d[ch]//t[ch])
        return min(res)