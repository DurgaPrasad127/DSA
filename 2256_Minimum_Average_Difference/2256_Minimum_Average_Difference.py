class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        tot_sum = sum(nums)
        min_diff = float('inf')
        left_sum = 0
        bi = 0
        for i in range(len(nums)):
            left_sum += nums[i]
            left_avg = left_sum // (i+1)
            right_sum = tot_sum - left_sum
            right_cnt = len(nums) - i - 1
            if right_cnt == 0:
                right_avg = 0
            else:
                right_avg = right_sum // right_cnt
            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                bi = i
                min_diff = diff
        return bi