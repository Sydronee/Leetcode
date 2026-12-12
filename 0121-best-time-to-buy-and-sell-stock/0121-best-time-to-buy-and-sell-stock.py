class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profitMax=0
        minVal=prices[0]

        for i in prices:
            minVal=min(minVal, i)
            profitMax=max(profitMax, i-minVal)
        
        return profitMax