class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        c_occurrence = {}

        for r_index in range(9):
            row = board[r_index]
            r_occurence = {}
            for number in row:
                if number != '.':
                    r_occurence[number] = r_occurence.get(number, 0) + 1
                    if r_occurence[number] > 1:
                        return False
            for index in range(9):
                if board[r_index][index] != '.':
                    c_occurrence[index] = c_occurrence.get(index, [])
                    c_occurrence[index].append(board[r_index][index])
        
        for list_of_nums in c_occurrence.values():
            if len(set(list_of_nums)) != len(list_of_nums):
                return False

        for row_start in range(0, 9, 3):
            for col_start in range(0,9,3):
                box_list = (board[row_start][col_start:col_start+3] + board[row_start+1][col_start:col_start+3] + board[row_start+2][col_start:col_start+3])
                b_occurrence = {}
                for number in box_list:
                    if number != '.':
                        b_occurrence[number] = b_occurrence.get(number, 0) + 1
                for key, n_of_occ in b_occurrence.items():
                    if n_of_occ > 1:
                        return False

        
        return True
        

            
            



                    

            
        
                

        
        