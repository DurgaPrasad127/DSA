class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        res = 0
        for n in nums:
            if n in seen:
                res += 1
            else:
                seen.add(n)
        return res