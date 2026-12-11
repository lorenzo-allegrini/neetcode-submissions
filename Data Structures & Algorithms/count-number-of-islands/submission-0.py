class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        seen = set()
        islands = 0

        def dfs(r, c):
            seen.add((r,c))
            if 0 < r and grid[r-1][c] == '1' and (r-1, c) not in seen:
                dfs(r-1, c)
            if r < len(grid) - 1 and grid[r+1][c] == '1' and (r + 1, c) not in seen:
                dfs(r+1, c)
            if 0 < c and grid[r][c-1] == '1' and (r, c-1) not in seen:
                dfs(r, c-1)
            if c < len(row) - 1 and grid[r][c+1] == '1' and (r, c + 1) not in seen:
                dfs(r, c + 1)

        for index, row in enumerate(grid):
            for col in range(len(row)):
                if grid[index][col] == '1':
                    if ((index, col)) not in seen:
                        islands += 1
                        dfs(index, col)

        
        return islands
                




        