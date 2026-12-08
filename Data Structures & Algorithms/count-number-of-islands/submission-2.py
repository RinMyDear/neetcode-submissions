class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited=set()
        r=len(grid)
        c=len(grid[0])

        def dfs(row,col):
            if not (0<=row<=r-1 and 0<=col<=c-1):
                return False
            if (row,col) in visited or grid[row][col]=="0":
                return False
            visited.add((row,col))
            dfs(row-1,col)
            dfs(row+1,col)
            dfs(row,col-1)
            dfs(row,col+1)
            return True
        count=0
        for row in range(r):
            for col in range(c):
                if grid[row][col]=="1" and dfs(row,col)!=False:
                    count+=1
        return count