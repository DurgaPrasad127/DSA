class Solution:
    def decompressRLElist(self, nums: list[int]) -> list[int]:
        res = []
        i = 1
        while i < len(nums):
            while nums[i-1]:
                res.append(nums[i])
                nums[i-1] -= 1
            i += 2
        return res