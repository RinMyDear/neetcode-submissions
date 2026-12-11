class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        total=sum(nums)
        curr=-2**30
        curr2=2**30
        all_max=curr
        all_min=curr2
        for i in range(len(nums)):
            curr=max(nums[i],curr+nums[i])
            all_max=max(all_max,curr)
            curr2=min(nums[i],curr2+nums[i])
            all_min=min(all_min,curr2)
        all_max2=total-all_min
        if all_max2==0:
            return all_max
        return max(all_max,all_max2)