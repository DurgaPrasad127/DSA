class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:
        res = []
        for num in range(left,right+1):
            t = num
            while t:
                d = t % 10
                if d == 0 or num % d != 0:
                    break
                t //= 10
            else:    
                res.append(num)
        return res