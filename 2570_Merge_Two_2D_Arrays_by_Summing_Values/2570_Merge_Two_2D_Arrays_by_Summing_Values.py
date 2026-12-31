class Solution:
    def mergeArrays(self, nums1, nums2):
        i, j = 0, 0
        res = []  
        while i < len(nums1) and j < len(nums2):
            if nums1[i][0] == nums2[j][0]:
                res.append([nums1[i][0], nums1[i][1] + nums2[j][1]])
                i += 1
                j += 1
            elif nums1[i][0] < nums2[j][0]:
                res.append(nums1[i])
                i += 1
            else:
                res.append(nums2[j])
                j += 1
        res.extend(nums1[i:])
        res.extend(nums2[j:])
        return res

"""
class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        res = []
        for i in range(len(nums1)):
            arr = []
            for j in range(len(nums2)):
                if nums1[i][0] == nums2[j][0]:
                    arr.append(nums1[i][0])
                    arr.append(nums1[i][1]+nums2[j][1])
            
            arr.append(nums1[i]) 
            arr.append(nums2[j])
            res.append(arr)
        print(res)
"""