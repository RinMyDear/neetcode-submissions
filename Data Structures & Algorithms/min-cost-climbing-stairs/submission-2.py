class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        memo={}
        def search(n):
            if n==1:
                return min(0,cost[0])
            if n==0:
                return 0
            if n in memo:
                return memo[n]
            tc=min(search(n-1)+cost[n-1],search(n-2)+cost[n-2])
            memo[n]=tc
            return tc
        return min(search(len(cost)-1)+cost[-1],search(len(cost)-2)+cost[-2])