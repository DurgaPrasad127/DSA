class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        n = len(nums)
        for i in range(n):
            s = str(nums[i])
            nums.append(int(s[::-1]))
        return len(set(nums))

"""
class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        res = set(nums)
        for num in nums:
            s = str(num)
            res.add(int(s[::-1]))
        return len(res)
"""