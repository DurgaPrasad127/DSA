class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        arr = list(s)
        arr.sort(reverse = True)
        res = arr[1:] + arr[:1]
        return "".join(res)