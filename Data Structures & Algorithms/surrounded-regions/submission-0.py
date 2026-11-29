class Solution:
    def solve(self, board: List[List[str]]) -> None:
        not_surround=set()
        row=len(board)
        col=len(board[0])
        def dfs(r,c):
            if not (0<=r<=row-1 and 0<=c<=col-1):
                return
            if board[r][c]=="X":
                return
            if board[r][c]=="O" and (r,c) not in not_surround:
                not_surround.add((r,c))
                dfs(r-1,c)
                dfs(r+1,c)
                dfs(r,c+1)
                dfs(r,c-1)
        for i in range(row):
            if board[i][0]=="O":
                dfs(i,0)
            if board[i][col-1]=="O":
                dfs(i,col-1)
        for j in range(col):
            if board[0][j]=="O":
                dfs(0,j)
            if board[row-1][j]=="O":
                dfs(row-1,j)
        
        for i in range(row):
            for j in range(col):
                if board[i][j]=="O" and (i,j) not in not_surround:
                    board[i][j]="X"