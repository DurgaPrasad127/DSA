class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        chs = list(s)
        tot_shift = 0
        for i in range(len(s) - 1, -1, -1):
            tot_shift = (tot_shift + shifts[i])
            new_pos = (ord(chs[i]) - ord('a') + tot_shift) % 26
            chs[i] = chr(new_pos + ord('a'))
        return "".join(chs)