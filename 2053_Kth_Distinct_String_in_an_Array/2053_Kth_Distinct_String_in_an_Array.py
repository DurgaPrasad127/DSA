class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        i = 0
        while i < len(arr) and k >= 1:
            if arr.count(arr[i]) == 1:
                if k == 1:
                    return arr[i]
                k -= 1
            i += 1
        return ""    

        """
        d = defaultdict(int)
        for ch in arr:
            d[ch] += 1
        ds = dict(sorted(d.items(), key = lambda x: x[1]))
        for i in ds.keys():
            if k > 1:
                k -= 1
                continue
            return i
        return ""

        from collections import Counter

class Solution:
    def kthDistinct(self, arr, k: int) -> str:
        c = Counter(arr)
        for v in arr:
            if c[v] == 1:
                k -= 1
                if k == 0:
                    return v
        return ""
        """