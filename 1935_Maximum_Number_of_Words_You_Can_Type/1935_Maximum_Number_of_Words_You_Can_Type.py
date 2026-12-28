class Solution:
    def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
        words = text.split()
        res = 0
        for word in words:
            for ch in brokenLetters:
                if ch in word:
                    break
            else:       #New For loop executes only when the inner loop is not broken, i.e. when the word does not contain any broken letter
                res += 1
        return res