class Solution:
    def canJump(self, nums: List[int]) -> bool:
        length=len(nums)
        #result=[0]*length
        #result[0]=nums[0]
        furthest=0
        for index in range(length):
            if index>furthest:
                return False
            maxl=index+nums[index]
            furthest=max(maxl,furthest)
        return True

            