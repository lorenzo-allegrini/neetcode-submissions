class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        directions = ((1,0), (-1,0), (0,1), (0,-1))
        max_islands = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != 1:
                    continue
                
                current = 1
                grid[row][col] = 0

                stack = [(row, col)]

                while stack:
                    r, c = stack.pop()
                    for dx, dy in directions:
                        dr, dc = r + dx, c + dy
                    
                        if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == 1:
                            current += 1
                            grid[dr][dc] = 0
                            stack.append((dr, dc))

                max_islands = max(max_islands, current)


        return max_islands