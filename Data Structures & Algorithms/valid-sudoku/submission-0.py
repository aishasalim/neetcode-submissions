class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for k in range(len(board)):
            # for rows
            without_dots = [x for x in board[k] if x != "."]
            set_list = set(without_dots)
            if len(without_dots) != len(set_list):
                return False
        
            # for columns
            without_dots = []
            for col in range(len(board)):
                if board[col][k]  != ".":
                    without_dots.append(board[col][k])
            set_list = set(without_dots)
            if len(without_dots) != len(set_list):
                return False
        
        value_r, value_r2 = 0, 3
        value_c, value_c2 = 0, 3
        while value_r < 9:
            block = []
            for row in range(value_r, value_r2):
                for col in range(value_c, value_c2):
                    if board[row][col] != ".":
                            block.append(board[row][col])
                            
            if len(set(block)) != len(block):
                return False
            value_c += 3
            value_c2 += 3
            if value_c == 9:
                value_c, value_c2 = 0, 3
                value_r += 3
                value_r2 += 3
        return True
            
                
            
