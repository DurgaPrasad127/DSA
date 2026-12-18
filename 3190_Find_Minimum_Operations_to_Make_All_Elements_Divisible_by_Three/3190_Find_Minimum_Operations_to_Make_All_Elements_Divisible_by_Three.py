class Solution:
    def minimumOperations(self, nums) -> int:
        ops = 0
        for num in nums:
            if num % 3 != 0:
                ops += 1
        return ops