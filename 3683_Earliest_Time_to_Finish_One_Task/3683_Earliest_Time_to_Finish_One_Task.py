class Solution:
    def earliestTime(self, tasks) -> int:
        return min([sum(t) for t in tasks])