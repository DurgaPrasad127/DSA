class Solution:
    def secondHighest(self, s: str) -> int:
        t = set()
        for ch in s:
            if ch in "0123456789":
                t.add(ch)
        l = list(t)
        l.sort()
        #print(l)
        return int(l[-2]) if len(l) >= 2 else -1