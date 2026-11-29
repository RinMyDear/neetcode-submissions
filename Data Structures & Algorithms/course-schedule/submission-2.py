class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph=dict()
        for i in range(numCourses):
            graph[i]=[]
        for course,pre in prerequisites:
            graph[course].append(pre)
        path=set()
        visited=set()
        def dfs(n):
            if n in path:
                return False
            if n in visited:
                return True
            else:
                path.add(n)
                for course in graph[n]:
                    if dfs(course)==False:
                        return False
            path.remove(n)
            visited.add(n)
            return True
        for i in range(numCourses):
            if dfs(i)==False:
                return False
        return True