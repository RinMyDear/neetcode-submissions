class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]
        path=[]
        def dfs(n):
            #if n==len(nums):
            result.append(path.copy())
                #return
            for i in range(n,len(nums)):
                path.append(nums[i])
                dfs(i+1)
                path.pop()
        dfs(0)
        return result