from collections import defaultdict
class Solution:
    def minSteps(self, s: str, t: str) -> int:
        ds = defaultdict(int)
        dt = defaultdict(int)
        for ch in s:
            ds[ch] += 1
        for ch in t:
            dt[ch] += 1
        res = 0
        for ch in ds:
            if ds[ch] > dt[ch]:
                res += ds[ch] - dt[ch]
        return res
"""
from collections import Counter

class Solution:
    def minSteps(self, s: str, t: str) -> int:
        return (Counter(s) - Counter(t)).total()
"""