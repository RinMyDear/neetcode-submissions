class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        length=len(nums)
        sum_num=sum(nums)
        all_time_high_1=-2**30
        current1=0
        for i in range(length):
            current1=max(nums[i],current1+nums[i])
            all_time_high_1=max(all_time_high_1,current1)
        all_time_low_2=0
        current2=0
        for j in range(length):
            current2=min(nums[j],current2+nums[j])
            all_time_low_2=min(all_time_low_2,current2)
        if all_time_low_2==sum_num:
            all_time_high_2=max(nums)
        else:
            all_time_high_2=sum_num-all_time_low_2
        return max(all_time_high_1,all_time_high_2)