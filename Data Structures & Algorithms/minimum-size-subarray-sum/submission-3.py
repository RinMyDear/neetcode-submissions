class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        left=0
        right=0
        total=0
        minimum=2**30
        while right<len(nums):
            total+=nums[right]
            while total>=target:
                minimum=min(minimum,right-left+1)
                total-=nums[left]
                left+=1
            right+=1
        if minimum==2**30:
            return 0
        return minimum