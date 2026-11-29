class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        path=set()
        length=len(word)
        r=len(board)
        c=len(board[0])
        def dfs(row,col,index):
            if not (0<=row<=r-1 and 0<=col<=c-1):
                return False
            if (row,col) in path:
                return False
            if board[row][col]!=word[index]:
                return False
            path.add((row,col))
            if index==length-1:
                return True
            a1=dfs(row-1,col,index+1)
            a2=dfs(row+1,col,index+1)
            a3=dfs(row,col-1,index+1)
            a4=dfs(row,col+1,index+1)
            if a1 or a2 or a3 or a4==True:
                return True
            path.remove((row,col))
        for r1 in range(r):
            for c1 in range(c):
                if dfs(r1,c1,0)==True:
                    return True
        return False