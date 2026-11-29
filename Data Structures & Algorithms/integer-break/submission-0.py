class Solution:
    def integerBreak(self, n: int) -> int:
        dp=[0]*(n+1)
        for num in range(2,n+1):
            for j in range(1,num):
                maxp=max(dp[j]*(num-j),j*(num-j))
                dp[num]=max(dp[num],maxp)
        return dp[n]
        
        