class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph=dict()
        for course,pre in prerequisites:
            if course not in graph:
                graph[course]=[pre]
            else:
                graph[course].append(pre)
        for course in range(numCourses):
            if course not in graph:
                graph[course]=[]
        visited=set()
        path=set()
        def dfs(n):
            if n in path:
                return False
            if n in visited:
                return True
            else:
                path.add(n)
                if graph[n]:
                    for pre in graph[n]:
                        if dfs(pre)==False:
                            return False
            path.remove(n)
            visited.add(n)
            return True
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True