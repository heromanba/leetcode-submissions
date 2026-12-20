class Solution:
    def totalNQueens(self, n: int) -> int:
        
        cols_taken = set()
        diag1_taken = set() # top left to bottom right diag col-row is constant
        diag2_taken = set() # bottom left to rop right diag col+row is constant

        ret = 0

        def check_valid(row, col):
            if col in cols_taken:
                return False
            if col-row in diag1_taken:
                return False
            if col+row in diag2_taken:
                return False
            return True
        
        def backtrack(row, board):
            nonlocal n
            if row == n:
                nonlocal ret
                ret += 1
                return
            for col in range(n):
                if check_valid(row, col):

                    # mark as queen
                    board[row] = col
                    cols_taken.add(col)
                    diag1_taken.add(col-row)
                    diag2_taken.add(col+row)

                    backtrack(row+1, board)
                    
                    # backtrack
                    board[row] = None
                    cols_taken.remove(col)
                    diag1_taken.remove(col-row)
                    diag2_taken.remove(col+row)

        backtrack(0, [None for _ in range(n)])        
        return ret

