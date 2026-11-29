class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left=0
        right=1
        maxp=0
        while right<=len(prices)-1:
            maxp=max(maxp,prices[right]-prices[left])
            if prices[right]<prices[left]:
                left=right
            right+=1
        return maxp
            