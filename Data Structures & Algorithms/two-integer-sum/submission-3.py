class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict1={}
        for i, num in enumerate(nums):
            wanted=target-num
            if wanted in dict1:
                return [dict1[wanted],i]
            else:
                dict1[num]=i