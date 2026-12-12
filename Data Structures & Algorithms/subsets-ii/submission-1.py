class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        path=[]
        result=[]
        def dfs(start):
            if start==len(nums):
                result.append(path.copy())
                return
            path.append(nums[start])
            dfs(start+1)
            path.pop()
            dfs(start+1)
        dfs(0)
        s=set()
        for j in result:
            s.add(tuple(j))
        result1=[list(i) for i in s]
        return result1