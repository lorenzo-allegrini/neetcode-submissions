class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ## row check
        for row in board:
            row_of_nums = [number for number in row if number != '.'] 
            if len(set(row_of_nums)) != len(row_of_nums):
                return False
        
        ## col check
        col_check = [[] for i in range(9)]
        for row in board:
            for i in range(9):
                number = row[i]
                if number != '.':
                    col_check[i].append(number)
        for columns in col_check:
            if len(set(columns)) != len(columns):
                return False

        ## 3 by 3 check
        for i in range(0, 9, 3):
            b_rectangle = board[i:i+3]
            for index in range(0,9,3):
                square = b_rectangle[0][index:index+3] + b_rectangle[1][index:index+3] + b_rectangle[2][index:index+3]
                square_list = [_ for _ in square if _ != '.']
                if len(square_list) != len(set(square_list)):
                    return False
    
        return True




        