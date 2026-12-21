class Solution:
    def numberOfPairs(self, nums1, nums2, k: int) -> int:
        pairs = 0
        i = j = 0
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i] % (nums2[j] * k) == 0:
                    pairs += 1
        return pairs