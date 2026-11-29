class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        ans=[]
        first=0
        while first < len(nums)-2:
            target=-nums[first]
            p1=first+1
            p2=len(nums)-1
            while p1<p2:
                if nums[p1]+nums[p2]<target:
                    p1+=1
                elif nums[p1]+nums[p2]>target:
                    p2-=1
                elif nums[p1]+nums[p2]==target:
                    ans.append([nums[first],nums[p1],nums[p2]])
                    p1+=1
                    p2-=1
            first+=1
        set1 = set(tuple(x) for x in ans)
        ans = [list(x) for x in set1]
        return ans