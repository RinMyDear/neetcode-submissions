class Solution:
    def climbStairs(self, n: int) -> int:
        memo={}
        def dp(num):
            if num==0:
                return 1
            if num==1:
                return 1
            if num in memo:
                return memo[num]
            answer=dp(num-1)+dp(num-2)
            memo[num]=answer
            return answer
        return dp(n)