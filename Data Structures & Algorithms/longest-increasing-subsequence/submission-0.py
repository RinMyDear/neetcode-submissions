class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        length=len(nums)
        dp=[1]*(length+1)
        dp[0]=1
        for index in range(length):
            for j in range(index):
                if nums[j]<nums[index]:
                    dp[index+1]=max(dp[j+1]+1,dp[index+1])
        return max(dp)