class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod = 10 ** 9 + 7
        ans = 1
        for _ in range(n):
            if k == 0:
                ans = (ans * 25) % mod
            else:
                ans = (ans * 26) % mod
                k -= 1
        return ans