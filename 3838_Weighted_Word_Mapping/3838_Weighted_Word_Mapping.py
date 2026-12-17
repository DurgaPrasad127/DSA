class Solution:
    def mapWordWeights(self, words, weights) -> str:
        letters = 'zyxwvutsrqponmlkjihgfedcba'
        res = ''
        for i in range(len(words)):
            ans = 0
            for j in range(len(words[i])):
                idx = abs(25 - letters.index(words[i][j]))
                ans += weights[idx]
            l = ans % 26
            res += letters[l]
        return res