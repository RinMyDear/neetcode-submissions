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
            for index in range(start,len(nums)):
                path.append(nums[index])
                dfs(index)
                path.pop()
        dfs(0)
        return result