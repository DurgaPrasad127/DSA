class Solution:
    def totalWaviness(self, num1: int, num2: int) -> int:
        res = 0
        for num in range(num1,num2 + 1):
            if num < 100:
                continue
            d = []
            while num:
                d.append(num % 10)
                num //= 10
            for i in range(2,len(d)):
                if d[i-2] < d[i-1] > d[i] or d[i-2] > d[i-1] < d[i]:
                    res += 1
        return res