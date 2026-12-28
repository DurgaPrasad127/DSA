class Solution:
    def checkArithmeticSubarrays(self, nums: list[int], l: list[int], r: list[int]) -> list[bool]:
        i = 0
        res = []
        while i < len(l):
            t = nums[l[i]:r[i]+1]
            #print(t)
            t.sort()
            res.append(has_equal_diff(t))
            i += 1
        return res
        
def has_equal_diff(arr):
    if len(arr) <= 2:
        return True
    diff = arr[1] - arr[0]
    for i in range(2, len(arr)):
        if arr[i] - arr[i - 1] != diff:
            return False
    return True