class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        vs = sorted([ch for ch in s if ch in vowels])
        t = list(s)
        vi = 0
        for i in range(len(t)):
            if t[i] in vowels:
                t[i] = vs[vi]
                vi += 1
        return "".join(t)