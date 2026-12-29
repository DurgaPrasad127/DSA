class Solution:
    def hasSameDigits(self, s: str) -> bool:
        while len(s) > 2:
            s = new_str(s)
        return s[0] == s[1]

def new_str(ns: str) -> str:
    i = 1
    t = ""    
    while i < len(ns):
        t += str((int(ns[i-1]) + int(ns[i])) % 10)
        i += 1
    return t
    