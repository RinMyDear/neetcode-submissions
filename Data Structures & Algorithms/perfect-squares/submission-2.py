class Solution:
    def numSquares(self, n: int) -> int:
        dp=[2**30]*(n+1)
        dp[0]=0
        for i in range(1,n+1):
            j=1
            while j**2<=i:
                if dp[i-j**2]!=2**30:
                    dp[i]=min(dp[i],dp[i-j**2]+1)
                j+=1
        return dp[-1]

