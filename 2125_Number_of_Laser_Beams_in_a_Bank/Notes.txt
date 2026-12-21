class Solution:
    def numberOfBeams(self, bank: list[str]) -> int:
        res = 0
        one = []
        for i in range(len(bank)):
            if "1" in bank[i]:
                one.append(bank[i].count("1"))
        for i in range(1,len(one)):
            res += one[i-1] * one[i]
        return res