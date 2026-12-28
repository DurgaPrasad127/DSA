class Solution:
    def findMissingAndRepeatedValues(self, grid):
        s = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] in s:
                    a = grid[i][j]
                else:
                    s.add(grid[i][j])
        total = set(range(1, len(grid) ** 2 + 1))
        b = (total - s).pop()
        return [a,b]

"""
class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        s = set()
        a = 0
        for row in grid:
            for val in row:
                if val in s:
                    a = val
                else:
                    s.add(val)

        m = len(grid) ** 2
        expected_sum = m * (m + 1) // 2
        b = expected_sum - sum(s)
        return [a, b]
"""