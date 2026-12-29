class Solution:
    def maximumNumberOfStringPairs(self, words) -> int:
        seen = set()
        res = 0
        for word in words:
            if word[::-1] in seen:
                res += 1
            else:
                seen.add(word)
        return res