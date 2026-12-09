class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp=[2**30]*(amount+1)
        dp[0]=0
        for i in range(1,amount+1):
            for coin in coins:
                if (i-coin)>=0 and dp[i-coin]!=2**30:
                    dp[i]=min(dp[i],dp[i-coin]+1)
        if dp[-1]==2**30:
            return -1
        else:
            return dp[-1]