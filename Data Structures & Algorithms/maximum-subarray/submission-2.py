class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        length=len(nums)
        current=0
        maxs=nums[0]
        for i in range(length):
            current=max(current+nums[i],nums[i])
            maxs=max(current,maxs)
        return maxs