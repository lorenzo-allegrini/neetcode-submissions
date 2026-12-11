
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        seen = set()

        for row in range(rows):
            for col in range(cols):
                if board[row][col] != "O" or (row, col) in seen:
                    continue

                stack = deque([(row, col)])
                visited = {(row, col)}

                while stack:
                    r, c = stack.pop()

                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc

                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and board[nr][nc] == "O"
                            and (nr, nc) not in visited
                        ):
                            visited.add((nr, nc))
                            stack.append((nr, nc))

                seen.update(visited)

                if any(
                    r == 0 or r == rows - 1 or c == 0 or c == cols - 1
                    for r, c in visited
                ):
                    continue

                for r, c in visited:
                    board[r][c] = "X"