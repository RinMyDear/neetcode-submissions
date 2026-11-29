class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges)!=n-1:
            return False
        graph=dict()
        for i in range(n):
            graph[i]=[]
        for first,second in edges:
            graph[first].append(second)
            graph[second].append(first)
        
        #path=set()
        visited=set()
        def dfs(node):
            if node in visited:
                return True
            else:
                visited.add(node)
                for neighbor in graph[node]:
                    dfs(neighbor)
        dfs(0)
        if len(visited)!=n:
            return False
        return True