class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row=len(heights)
        col=len(heights[0])
        P=set()
        A=set()
        def dfs(r,c,ocean):
            ocean.add((r,c))
            for i in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr=r+i[0]
                nc=c+i[1]
                if (0<=nr<=row-1 and 0<=nc<=col-1):
                    if (nr,nc) not in ocean:
                        if heights[r][c]<=heights[nr][nc]:
                            ocean.add((nr,nc))
                            dfs(nr,nc,ocean)
        
        for i in range(row):
            dfs(i,0,P)
            dfs(i,col-1,A)
        for j in range(col):
            dfs(0,j,P)
            dfs(row-1,j,A)
        combined=P&A
        result=[]
        for i in combined:
            result.append(list(i))
        return result