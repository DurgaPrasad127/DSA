from collections import defaultdict
class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        d = defaultdict(int)
        for ch in text:
            if ch in "balloon":
                d[ch] += 1
        return min(d['b'],d['a'],d['l']//2,d['o']//2,d['n'])