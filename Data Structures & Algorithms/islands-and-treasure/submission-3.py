class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        directions = ((1, 0), (-1, 0), (0, 1), (0, -1))
        INF = 2147483647
        queue = deque()

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    queue.append((row, col, 0))

        while queue:
            r, c, dist = queue.popleft()

            for dx, dy in directions:
                dr, dc = r + dx, c + dy

                if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == INF:
                    grid[dr][dc] = dist + 1
                    queue.append((dr, dc, dist + 1))