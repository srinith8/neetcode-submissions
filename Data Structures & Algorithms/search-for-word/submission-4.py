class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row,col=len(board),len(board[0])
        def backtrack(r,c,idx):
            if idx==len(word):
                return True
            if r<0 or r >= row or c<0 or c >= col or board[r][c]!=word[idx]:
                return False
            temp=board[r][c]
            board[r][c]="#"

            for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)):
                if backtrack(dr+r,dc+c,idx+1):
                    board[r][c]=temp
                    return True
            board[r][c]=temp
            return False
        for r in range(row):
            for c in range(col):
                if board[r][c]==word[0] and backtrack(r,c,0):
                    return True
        return False
        