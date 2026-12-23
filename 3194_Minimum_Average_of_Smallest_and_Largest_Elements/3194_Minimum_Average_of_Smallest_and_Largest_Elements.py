class Solution:
    def minimumAverage(self, nums) -> float:
        avgs = []
        while nums:
            mn = min(nums)
            mx = max(nums)
            avgs.append((mn+mx)/2)
            nums.remove(mn)
            nums.remove(mx)
        return min(avgs)