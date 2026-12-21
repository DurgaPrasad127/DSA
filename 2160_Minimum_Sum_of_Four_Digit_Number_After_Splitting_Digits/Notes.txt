class Solution:
    def minimumSum(self, num: int) -> int:
        s = str(num)
        sl = []
        for ch in range(len(s)):
            sl.append(str(s[ch]))
        sl.sort()
        return int(sl[0] + sl[3]) + int(sl[1] + sl[2])