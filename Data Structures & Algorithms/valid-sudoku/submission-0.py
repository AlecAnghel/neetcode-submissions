class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # We can take an approach where we check columns, then rows, then boxes

        # check columns
        # lets use a set for checking duplicates
        row_length = len(board)
        col_length = len(board[0])

        for i in range(col_length):
            seen_c = set()
            for j in range(row_length):
                if board[j][i] == ".":
                    continue
                else:
                    if int(board[j][i]) in seen_c:
                        return False
                    else:
                        seen_c.add(int(board[j][i]))
        
        # check rows
        for i in range(row_length):
            seen_r = set()
            for j in range(col_length):
                if board[i][j] == ".":
                    continue
                else:
                    if int(board[i][j]) in seen_r:
                        return False
                    else:
                        seen_r.add(int(board[i][j]))


        # check boxes
        # for boxes we check index 0,0 3,0 6,0
                                #  3,0 3,3 3,6
                                #  6,0 6,3 6,6 
        
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen_box = set()
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        val = board[r][c]
                        if val == ".":
                            continue
                        if val in seen_box:
                            return False
                        seen_box.add(val)

        return True