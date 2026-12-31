class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])

        directions = ((1, 0), (0, 1), (-1, 0), (0, -1))

        for row in range(rows):
            for col in range(cols):
                if board[row][col] != word[0]:
                    continue

                stack = [(row, col, 0, {(row, col)})]

                while stack:
                    r, c, i, visited = stack.pop()

                    if i == len(word) - 1:
                        return True

                    for dx, dy in directions:
                        dr = r + dx
                        dc = c + dy

                        if (0 <= dr < rows and
                            0 <= dc < cols and
                            (dr, dc) not in visited and
                            board[dr][dc] == word[i + 1]):

                            stack.append((
                                dr, dc, i + 1, visited | {(dr, dc)}
                            ))

        return False
        