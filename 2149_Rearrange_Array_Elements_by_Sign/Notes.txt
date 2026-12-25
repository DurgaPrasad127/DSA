class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p = []
        n = []
        for i in range(len(nums)):
            if nums[i] < 0:
                n.append(nums[i])
            else:
                p.append(nums[i])
        res = []
        for i in range(len(p)):
            res.extend([p[i],n[i]])
        return res