class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        pairs = 0
        freq = {}
        for j in range(d, len(nums)):
            idgs = sum(map(int, str(nums[j - d])))
            freq[idgs] = freq.get(idgs, 0) + 1
            jdgs = sum(map(int, str(nums[j])))
            if jdgs in freq:
                pairs += freq[jdgs]
        #print(pairs)
        return pairs
        
        """pairs = 0
        i = 0
        j = d
        while i + d < len(nums):
            idgs = sum(map(int, str(nums[i]))) 
            jdgs = sum(map(int, str(nums[j])))
            if idgs == jdgs:
                pairs += 1
            j += 1
            if j == len(nums):
                i += 1
                j = i + d
        print(pairs)
        return pairs"""
        
        """pairs = 0
        i = 0; j = 1
        while i < len(nums) and (j - i) >= d:
            idgs = sum(map(int, str(nums[i]))) 
            jdgs = sum(map(int, str(nums[j-1])))
            if idgs == jdgs:
                pairs += 1
            j += 1
            if j == len(nums):
                i += 1
                j = i + 1
        print(pairs)"""

        
        """pairs = 0
        for i in range(len(nums)):
            idgs = sum(map(int, str(nums[i])))
            for j in range(1, len(nums)):
                jdgs = sum(map(int, str(nums[j])))
                if j - i >= d and idgs == jdgs:
                           pairs += 1
        print(pairs)
        return pairs"""