from collections import deque
class Solution:
    def numSquares(self, n: int) -> int:
        dp=[2**30]*(n+1)
        dp[0]=0
        maxnum=deque()
        maxnum.append(1)
        for i in range(1,n+1):
            if i>=(maxnum[0]+1)**2:
                maxnum.appendleft(maxnum[0]+1)
            for j in maxnum:
                dp[i]=min(dp[i-j**2]+1,dp[i])
        return dp[n]