class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def check_row():
            for i in range(9):
                seen=set()
                for j in range(9):
                    if board[i][j]!="." and board[i][j]  not in seen:
                        seen.add(board[i][j])
                    elif board[i][j]!="." and board[i][j]  in seen:
                        return False
            return True            
                            

            
        def check_col():
            for j in range(9):
                seen=set()
                for i in range(9):
                    if board[i][j]!="." and board[i][j]  not in seen:
                        seen.add(board[i][j])
                    elif board[i][j]!="." and board[i][j]  in seen:
                        return False
            return True
            
        def check_box():
            for row in range(0, 9, 3):
                for col in range(0, 9, 3):
                    seen = set()

                    for i in range(row, row + 3):
                        for j in range(col, col + 3):

                            if board[i][j] != "." and board[i][j] not in seen:
                                seen.add(board[i][j])

                            elif board[i][j] != "." and board[i][j] in seen:
                                return False

            return True


            




        if check_row() and check_col() and check_box():
            return True
        else:
            return False            
        