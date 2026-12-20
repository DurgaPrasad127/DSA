class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res = 0
        for i in range(len(nums)):
            mx = mn = nums[i]
            for j in range(i,len(nums)):
                if nums[j] > mx:
                    mx = nums[j]
                if nums[j] < mn:
                    mn = nums[j]
                res += mx - mn
        return res