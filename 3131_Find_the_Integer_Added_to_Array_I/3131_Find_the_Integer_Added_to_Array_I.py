class Solution:
    def addedInteger(self, nums1, nums2) -> int:
        return min(nums2) - min(nums1)
        """nums1.sort()
        nums2.sort()
        return nums2[0] - nums1[0]"""