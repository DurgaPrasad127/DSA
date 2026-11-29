class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        ns = set(nums)
        for x in ns:
            r = int(str(x)[::-1])
            if r not in ns:
                return x
        return -1