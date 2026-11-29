class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result=set()
        for i in range(0,len(nums)-2):
            if nums[i]>0:
                continue
            else:
                left=i+1
                right=len(nums)-1
                while left<right:
                    total=nums[left]+nums[right]
                    if total<-nums[i]:
                        left+=1
                    if total>-nums[i]:
                        right-=1
                    if total==-nums[i]:
                        result.add((nums[i],nums[left],nums[right]))
                        left+=1
                        right-=1
        resultlist=[]
        for i in result:
            resultlist.append(list(i))
        return resultlist