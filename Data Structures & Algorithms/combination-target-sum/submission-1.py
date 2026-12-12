class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result=[]
        path=[]
        def dfs(start):
            if sum(path)==target:
                result.append(path.copy())
                return
            if sum(path)>target:
                return
            if start==len(nums):
                return
            path.append(nums[start])
            dfs(start)
            path.pop()
            dfs(start+1)
        dfs(0)
        return result