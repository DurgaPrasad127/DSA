class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        res = 0
        for i in range(low,high+1):
            s = str(i)
            if len(s) % 2 != 0:
                continue 
            n = len(s) // 2
            if sum(int(ch) for ch in s[:n]) == sum(int(ch) for ch in s[n:]):
                res += 1
        return res
        """
            sd1 = s[:n]
            sd2 = s[n:]
            t1 = [int(ch) for ch in sd1]
            t2 = [int(ch) for ch in sd2]
            if sum(t1) == sum(t2):
                res += 1
        return res
        """