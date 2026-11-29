class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        graph=dict()
        for i in range(n):
            graph[i]=[]
        for first,second in edges:
            graph[first].append(second)
            graph[second].append(first)
        
        visited=set()
        count=0
        def dfs(node):
            if node in visited:
                return
            else:
                visited.add(node)
                for j in graph[node]:
                    dfs(j)
            return True
        
        for k in range(n):
            if dfs(k)==True:
                count+=1
        return count