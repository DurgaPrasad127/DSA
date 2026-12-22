class Solution:
    def sumIndicesWithKSetBits(self, nums, k: int) -> int:
        idx = []
        res = 0
        for i in range(len(nums)):
            idx.append(bin(i)[2:])
            if idx[i].count("1") == k:
                res += nums[i]
        return res