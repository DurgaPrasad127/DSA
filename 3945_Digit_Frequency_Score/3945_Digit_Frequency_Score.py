class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        d = {}
        while n:
            dg = n % 10
            n //= 10
            if dg in d:
                d[dg] += 1
            else:
                d[dg] = 1
        res = 0
        for k, v in d.items():
            res += k * v
        return res