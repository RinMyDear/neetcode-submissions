class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        row=len(grid)
        col=len(grid[0])
        maxarea=0
        def dfs(r,c):
            nonlocal area
            if not (0<=r<=row-1 and 0<=c<=col-1):
                return
            if grid[r][c]!=1:
                return
            area+=1
            grid[r][c]=0
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    area=0
                    dfs(i,j)
                    maxarea=max(maxarea,area)
        return maxarea