class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        row=len(grid)
        col=len(grid[0])
        visited=[]
        count=0
        def dfs(r,c):
            if not (0<=r<=row-1 and 0<=c<=col-1):
                return
            if grid[r][c]=="0":
                return
            visited.append((ir,ic))
            grid[r][c]="0"
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r,c-1)
        
        for ir in range(row):
            for ic in range(col):
                if grid[ir][ic]=="1" and (ir,ic) not in visited:
                    count+=1
                    #visited.append((ir,ic))
                    dfs(ir,ic)
        return count