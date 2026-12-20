class Solution:
    def getFinalState(self, nums, k: int, multiplier: int):
        while k != 0:
            mn = min(nums)
            idx = nums.index(mn)
            nums[idx] = mn * multiplier
            k -= 1
        return nums