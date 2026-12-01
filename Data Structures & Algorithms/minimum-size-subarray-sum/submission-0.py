class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left=0
        length=len(nums)
        totalsum=0
        result=2**30
        for right in range(length):
            totalsum+=nums[right]
            while totalsum>=target:
                result=min(result,right-left+1)
                totalsum-=nums[left]
                left+=1
        if result==2**30:
            return 0
        else:
            return result