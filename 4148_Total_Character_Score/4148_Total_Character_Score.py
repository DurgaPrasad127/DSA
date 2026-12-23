from collections import defaultdict
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d = defaultdict(int)
        for ch in word:
            d[ch] += 1
        res = 0
        for i in range(len(limits)):
            while d[chars[i]] and  limits[i]:
                d[chars[i]] -= 1
                limits[i] -= 1
                res += 1
        return res