class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            n_count = {}
            for number in row:
                if number != '.':
                    n_count[number] = n_count.get(number, 0) + 1
                    if n_count[number] > 1:
                        return False


        for col_index in range(9):
            n_count = {}
            for row_index in range(9):
                number = board[row_index][col_index]
                if number != '.':
                    n_count[number] = n_count.get(number, 0) + 1
                    if n_count[number] > 1:
                        return False

        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):

                n_count = {}

                for row_index in range(box_row, box_row + 3):
                    for col_index in range(box_col, box_col + 3):

                        number = board[row_index][col_index]

                        if number != '.':
                            n_count[number] = n_count.get(number, 0) + 1

                            if n_count[number] > 1:
                                return False

        return True

                    

            
        
                

        
        