from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        row=len(grid)
        col=len(grid[0])
        queue=deque()
        step=1
        for i in range(row):
            for j in range(col):
                if grid[i][j]==0:
                    queue.append([i,j])
        def bfs(r,c):
            if not (0<=r<=row-1 and 0<=c<=col-1):
                return
            if grid[r][c]==-1:
                return
            if grid[r][c]==(2**31-1):
                grid[r][c]=step
                queue.append([r,c])
        while queue:
            length=len(queue)
            for index in range(length):
                bfs(queue[0][0]-1,queue[0][1])
                bfs(queue[0][0]+1,queue[0][1])
                bfs(queue[0][0],queue[0][1]-1)
                bfs(queue[0][0],queue[0][1]+1)
                queue.popleft()
            step+=1
