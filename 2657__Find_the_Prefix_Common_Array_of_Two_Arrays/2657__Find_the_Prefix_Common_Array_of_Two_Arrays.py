class Solution:
    def findThePrefixCommonArray(self, A, B):
        seen = set()
        common = 0
        res = []
        for i in range(len(A)):
            if A[i] in seen:
                common += 1
            else:
                seen.add(A[i])
            if B[i] in seen:
                common += 1
            else:
                seen.add(B[i])
            res.append(common)
        return res