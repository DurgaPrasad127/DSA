from collections import Counter
class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        c = Counter(chars)
        res = 0
        for word in words:
            w = Counter(word)
            if w <= c:
                res += len(word)
        return res