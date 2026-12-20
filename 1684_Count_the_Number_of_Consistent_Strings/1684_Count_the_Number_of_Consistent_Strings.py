class Solution:
    def countConsistentStrings(self, allowed: str, words) -> int:
        alset = set(allowed)
        res = 0
        for word in words:
            is_valid = True
            for ch in word:
                if ch not in alset:
                    is_valid = False
                    break
            if is_valid:
                res += 1
        return res