class Solution:
    def solve(self, board: List[List[str]]) -> None:

        rows, cols = len(board), len(board[0])
        directions = ((1,0), (-1,0), (0,1), (0,-1))


        for row in range(rows):
            for col in range(cols):
                stack = deque()
                visited = set()
                if board[row][col] == "O":
                    stack.append((row, col))
                    visited.add((row, col))

                    while stack:
                        r, c = stack.pop()

                        for dx, dy in directions:
                            dr, dc = r + dx, c + dy

                            if 0 <= dr < rows and 0 <= dc < cols and board[dr][dc] == 'O' and (dr, dc) not in visited:
                                visited.add((dr, dc))
                                stack.append((dr, dc))
                
                if any(a==0 or a== rows - 1 or b==0 or b==cols - 1 for a,b in visited):
                        continue
                else:
                    for (a,b) in visited:
                        board[a][b] = 'X'

                    


        