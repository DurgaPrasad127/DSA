from collections import defaultdict
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        ds = defaultdict(list)
        dt = defaultdict(list)
        for i in range(len(s)):
            ds[s[i]].append(i)
            dt[t[i]].append(i)
        res = 0
        for ch in ds:
            for i,j in zip(ds[ch],dt[ch]):
                res += abs(i - j)
        return res