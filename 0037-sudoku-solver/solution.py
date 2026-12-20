class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        rows_taken = [0 for _ in range(9)]
        cols_taken = [0 for _ in range(9)]
        boxs_taken = [0 for _ in range(9)]

        empty_cells = []
        for i in range(9):
            for j in range(9):
                if board[i][j] == '.':
                    empty_cells.append((i, j))
                else:
                    # mark the number
                    rows_taken[i] |= ( 1 << (int(board[i][j])-1) )
                    cols_taken[j] |= ( 1 << (int(board[i][j])-1) )
                    boxs_taken[ (i//3)*3 + j//3 ] |= ( 1 << (int(board[i][j])-1) )

        def check_valid(row, col, n):
            if (rows_taken[row] >> (n-1)) & 1 == 1:
                # print('(rows_taken[i] >> (n-1)) & 1', row, col, n, )
                return False
            if (cols_taken[col] >> (n-1)) & 1 == 1:
                # print('(cols_taken[j] >> (n-1)) & 1', row, col, n, )
                return False
            if (boxs_taken[(row//3)*3 + col//3] >> (n-1)) & 1 == 1:
                # print('(boxs_taken[i//3 + j//3] >> (n-1)) & 1', row, col, n, )
                return False
            return True

        def backtrack(empty_cells, start):
            if start == len(empty_cells):
                # print('asdf')
                return True
            row, col = empty_cells[start]
            for i in range(1, 10):
                # print(start, row, col, i, check_valid(row, col, i))

                if check_valid(row, col, i):

                    # mark position
                    rows_taken[row] |= ( 1 << (i-1) )
                    cols_taken[col] |= ( 1 << (i-1) )
                    boxs_taken[ (row//3)*3 + col//3 ] |= ( 1 << (i-1) )

                    board[row][col] = str(i)
                    found_solution = backtrack(empty_cells, start+1)
                    if found_solution:
                        return True
                    
                    # backtrack
                    board[row][col] = '.'

                    # print('before rows_taken: ', row, col, i)
                    # for r in rows_taken:
                    #     tmp = ''
                    #     for ii in range(9, -1, -1):
                    #         if (r >> ii)&1 == 1:
                    #             tmp += '1'
                    #         else:
                    #             tmp += '0'
                    #     print(tmp)

                    rows_taken[row] ^= ( 1 << (i-1) )
                    cols_taken[col] ^= ( 1 << (i-1) )
                    boxs_taken[ (row//3)*3 + col//3 ] ^= ( 1 << (i-1) )
                    # print(rows_taken, cols_taken, boxs_taken)

                    # # print('after rows_taken: ', row, col, i, 1 << (i-1))
                    # for r in rows_taken:
                    #     tmp = ''
                    #     for ii in range(9, -1, -1):
                    #         if (r >> ii)&1 == 1:
                    #             tmp += '1'
                    #         else:
                    #             tmp += '0'
                    #     # print(tmp)

            return False

        backtrack(empty_cells, 0)
        
