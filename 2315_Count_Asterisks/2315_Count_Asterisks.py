class Solution:
    def countAsterisks(self, s: str) -> int:
        words = s.split("|")
        ast = 0
        for i in range(0,len(words),2):
            ast += words[i].count("*")
        return ast