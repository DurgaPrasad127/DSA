class Solution:
    def replaceDigits(self, s: str) -> str:
        for i in range(1, len(s), 2):
            ch, dg = s[i-1], s[i]
            nch = chr(ord(ch) + int(dg))
            #print(nch)
            s = s.replace(dg, nch, 1)
        return s