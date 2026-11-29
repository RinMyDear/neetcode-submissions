class Solution:
    def rob(self, nums: List[int]) -> int:
        #dp[n]=max(dp[n-2]+nums[n],dp[n-1])
        memory={}
        def search(n):
            if n==0:
                return nums[0]
            if n==1:
                return max(nums[1],nums[0])
            if n in memory:
                return memory[n]
            answer=max(search(n-2)+nums[n],search(n-1))
            memory[n]=answer
            return answer
        
        return search(len(nums)-1)