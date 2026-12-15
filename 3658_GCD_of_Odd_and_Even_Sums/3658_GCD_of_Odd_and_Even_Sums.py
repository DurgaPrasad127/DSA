import math
class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        so = se = 0
        for i in range(n*2):
            if i % 2 == 0:
                se += i
            else:
                so += i
        return math.gcd(so,se)