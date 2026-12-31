class Solution:
    def countSeniors(self, details) -> int:
        res = 0
        for i in range(len(details)):
            if details[i][11:13] > "60":
                res += 1
        return res