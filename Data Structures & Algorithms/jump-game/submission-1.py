class Solution:
    def canJump(self, nums: List[int]) -> bool:
        length=len(nums)
        dp=[False]*length
        maximum=nums[0]
        i=0
        while i <=maximum:
            maximum=max(maximum,i+nums[i])
            if maximum>=length-1:
                return True
            i+=1
        return False
            