class Solution:
    def minElement(self, nums) -> int:
        res = []
        for i in range(len(nums)):
            ds = 0
            while nums[i]:
                d = nums[i] % 10
                ds += d
                nums[i] //= 10
            res.append(ds)
        return min(res)