class Solution:
    def jump(self, nums: List[int]) -> int:
        fur=0
        length=len(nums)
        minn=0
        end=0
        for index in range(length-1):
            if index+nums[index]>fur:
                fur=index+nums[index]
            if index==end:
                end=fur
                minn+=1
        return minn