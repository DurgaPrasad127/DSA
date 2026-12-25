class Solution:
    def smallestIndex(self, nums) -> int:
        for i in range(len(nums)):
            ans = 0
            while nums[i]:
                d = nums[i] % 10
                ans += d
                nums[i] //= 10
            if ans == i:
                return i
        return -1