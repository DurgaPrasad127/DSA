class Solution:
    def hammingWeight(self, n: int) -> int:
        b = bin(n)[2:]
        cnt = 0

        for i in range(len(b)):
            #print(b[i])
            if b[i] == '1':
                cnt += 1
        return cnt