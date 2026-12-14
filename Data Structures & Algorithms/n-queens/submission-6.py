class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        result=[]
        board=[["."]*n for _ in range(n)]
        def is_safe(r,c):
            #straight 
            for i in range(r):
                if board[i][c]=="Q":
                    return False
            #left_up
            i,j=r-1,c-1
            while i>=0 and j>=0:
                if board[i][j]=="Q":
                    return False
                i-=1
                j-=1
            #right up
            i,j=r-1,c+1
            while i>=0 and j<n:
                if board[i][j]=="Q":
                    return False
                i-=1
                j+=1
            return True
        def backtrack(r):
            if r==n:
                result.append(["".join(row) for row in board])
                return
            for c in range(n):
                if not is_safe(r,c):
                    continue
                board[r][c]="Q"
                backtrack(r+1)
                board[r][c]="."
        backtrack(0)
        return result


                
        