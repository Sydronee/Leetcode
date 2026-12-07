class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minPrice=prices[0]
        maxProfit=0

        for i in prices:
            maxProfit=max(maxProfit, i-minPrice)
            minPrice=min(minPrice, i)
        
        return maxProfit

