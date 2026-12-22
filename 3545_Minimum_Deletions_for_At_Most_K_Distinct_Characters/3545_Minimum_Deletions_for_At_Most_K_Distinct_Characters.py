from collections import defaultdict
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d = defaultdict(int)
        for ch in s:
            d[ch] += 1
        #print(d)
        sorted_d = dict(sorted(d.items(), key=lambda x: x[1]))
        res = 0
        while len(sorted_d) > k:
            res += sorted_d.pop(next(iter(sorted_d)))
        #print(res)
        return res