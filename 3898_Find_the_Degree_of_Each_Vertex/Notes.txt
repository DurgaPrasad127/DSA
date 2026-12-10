class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        res = []
        for i in range(len(matrix)):
            cnt = 0
            for j in range(len(matrix[0])):
                if matrix[i][j] == 1:
                    cnt += 1
            res.append(cnt)
        return res