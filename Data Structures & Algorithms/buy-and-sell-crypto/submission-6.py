class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minPrice = float('inf')
        maxProfit = float('-inf')
        for p in prices:
            minPrice = min(minPrice,p)
            maxProfit = max(maxProfit, p-minPrice)
        return maxProfit