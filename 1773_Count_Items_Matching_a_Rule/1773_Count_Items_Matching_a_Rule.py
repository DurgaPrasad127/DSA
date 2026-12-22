class Solution:
    def countMatches(self, items: list[list[str]], ruleKey: str, ruleValue: str) -> int:
        res = 0
        for i in range(len(items)):
            if ruleKey == "type":
                r = 0
            elif ruleKey == "color":
                r = 1
            else:
                r = 2
            for j in range(len(items[0])):
                if ruleValue == items[i][j] and j == r:
                    res += 1
        return res