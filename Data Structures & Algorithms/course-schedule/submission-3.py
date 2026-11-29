class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        sequence=dict()
        for pre,after in prerequisites:
            if pre not in sequence:
                sequence[pre]=[after]
            else:
                sequence[pre].append(after)
        for i in range(numCourses):
            if i not in sequence:
                sequence[i]=[]
        visited=set()
        path=set()
        def dfs(n):
            if n in path:
                return False
            if n in visited:
                return True
            path.add(n)
            for nextone in sequence[n]:
                if dfs(nextone)==False:
                    return False
            path.remove(n)
            visited.add(n)
            return True

        for course in range(numCourses):
            if dfs(course)==False:
                return False
        return True