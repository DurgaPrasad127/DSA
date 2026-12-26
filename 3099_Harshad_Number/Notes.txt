class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        ans = x
        res = 0
        while ans:
            d = ans % 10
            res += d
            ans //= 10
        if x % res == 0:
            return res
        return -1