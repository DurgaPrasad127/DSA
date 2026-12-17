class Solution:
    def minPartitions(self, n: str) -> int:
        for digit in "987654321":
            if digit in n:
                return int(digit)
        return 0