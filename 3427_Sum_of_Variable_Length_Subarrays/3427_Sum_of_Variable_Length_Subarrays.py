class Solution:
    def subarraySum(self, nums) -> int:
        res = 0
        for i in range(len(nums)):
            start = max(0,i - nums[i])
            res += sum(nums[start:i+1])
        return res