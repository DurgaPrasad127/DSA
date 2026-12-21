class Solution:
    def arrayStringsAreEqual(self, word1: list[str], word2: list[str]) -> bool:
        w1 = w2 = ""
        for w in word1:
            w1 += w
        for w in word2:
            w2 += w
        return w1 == w2