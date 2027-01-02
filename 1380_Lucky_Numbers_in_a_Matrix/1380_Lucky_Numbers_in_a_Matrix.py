class Solution:
    def luckyNumbers(self, matrix: list[list[int]]) -> list[int]:
        mn = [min(row) for row in matrix]
        mx = [max(col) for col in zip(*matrix)]
        max_min = max(mn)
        min_max = min(mx)
        if max_min == min_max:
            return [max_min]
        return []