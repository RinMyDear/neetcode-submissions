class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        length=len(nums)
        d1=dict()
        for index in range(length):
            wanted=target-nums[index]
            if wanted not in d1:
                d1[nums[index]]=index
            else:
                wantedid=d1[wanted]
                return [wantedid,index]
