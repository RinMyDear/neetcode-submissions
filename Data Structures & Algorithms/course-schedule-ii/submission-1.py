class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        sequence=dict()
        for i in range(numCourses):
            sequence[i]=[]
        for after,pre in prerequisites:
            sequence[after].append(pre)
        visited=set()
        path=set()
        result=[]
        def dfs(node):
            if node in path:
                return False
            if node in visited:
                return True
            path.add(node)
            for nextc in sequence[node]:
                if dfs(nextc)==False:
                    return False
            path.remove(node)
            visited.add(node)
            result.append(node)
        for course in range(numCourses):
            if dfs(course)==False:
                return []
        return result