class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        i = 0
        
        for j in range(1, len(prices)):
            if prices[j] > prices[i]:
                curP = prices[j] - prices[i]
                maxP = max(maxP, curP)
            else:
                i = j
        
        return maxP