class Solution:
    def isPalindrome(self, x: int) -> bool:
        l = list(str(x))
        print(l)
        if l == l[::-1]:
            return True
        return False