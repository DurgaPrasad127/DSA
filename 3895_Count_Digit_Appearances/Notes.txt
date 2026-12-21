class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        res = 0
        for num in nums:
            for ch in str(num):
                if ch == str(digit):
                    res += 1
        return res