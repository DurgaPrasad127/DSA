class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        ans = 0
        for i in "abcdefghijklmnopqrstuvwxyz":
            if i in s and i in t: 
                ss = s.index(i) #s.find(i) can be used it also returns index
                tt = t.index(i) #but if not present returns -1 and for s.index(i):ValueError
                ans += abs(ss - tt)
        return ans