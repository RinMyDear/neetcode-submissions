class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result=[]
        path=[]
        candidates.sort()
        def dfs(start):
            if sum(path)==target:
                result.append(path.copy())
                return
            if sum(path)>target:
                return
            for index in range(start,len(candidates)):
                if index>start and candidates[index]==candidates[index-1]:
                    continue
                path.append(candidates[index])
                dfs(index+1)
                path.pop()
        dfs(0)
        return result
        