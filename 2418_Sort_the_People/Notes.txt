class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        d = dict(zip(heights,names))
        sorted_d = dict(sorted(d.items(), reverse=True))
        return [v for v in sorted_d.values()]