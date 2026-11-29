class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        day=len(prices)
        p=0
        for i in range(day-1):
            if prices[i]>=prices[i+1]:
                pass
            elif prices[i]<prices[i+1]:
                p+=prices[i+1]-prices[i]
        return p