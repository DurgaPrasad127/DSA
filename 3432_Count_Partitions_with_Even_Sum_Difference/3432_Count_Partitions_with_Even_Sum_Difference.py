class Solution:
    def countPartitions(self, nums) -> int:
        res = 0
        #print(nums[:0])
        for i in range(len(nums) - 1):
            if abs(sum(nums[:i+1]) - sum(nums[i+1:])) % 2 == 0:
                res += 1
        return res