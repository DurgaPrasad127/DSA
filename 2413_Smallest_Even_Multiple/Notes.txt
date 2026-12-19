class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        for i in range(n,n*3):
            if i % n == 0 and i % 2 == 0:
                return i