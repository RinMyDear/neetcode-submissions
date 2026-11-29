from collections import deque
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        queue=deque()
        time=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==2:
                    queue.append([i,j])
        def bfs(r,c):
            nonlocal queue
            if not (0<=r<=row-1 and 0<=c<=col-1):
                return
            if grid[r][c]==0:
                return
            if grid[r][c]==1:
                grid[r][c]=2
                queue.append([r,c])

        while queue:
            length=len(queue)
            for index in range(length):
                bfs(queue[0][0]-1,queue[0][1])

                bfs(queue[0][0]+1,queue[0][1])

                bfs(queue[0][0],queue[0][1]-1)

                bfs(queue[0][0],queue[0][1]+1)

                queue.popleft()
            time+=1
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    return -1
        return max(0,time-1)