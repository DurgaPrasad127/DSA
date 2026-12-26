class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        res = prices.copy()
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                if prices[j] <= prices[i]:
                    res[i] -= prices[j]
                    break
        return res