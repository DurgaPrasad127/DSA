class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        if word.lower() == word or word.upper() == word:
            return True
        if word[0] == word[0].upper() and word[1:] == word[1:].lower():
            return True
        return False