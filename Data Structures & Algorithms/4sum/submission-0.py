class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result=set()
        length=len(nums)
        for i in range(length-3):
            for j in range(i+1,length-2):
                left=j+1
                right=length-1
                while left<right:
                    total=nums[i]+nums[j]+nums[left]+nums[right]
                    if total<target:
                        left+=1
                    elif total>target:
                        right-=1
                    elif total==target:
                        result.add((nums[i],nums[j],nums[left],nums[right]))
                        left+=1
                        right-=1
        resultlist=[list(s) for s in result]
        return resultlist