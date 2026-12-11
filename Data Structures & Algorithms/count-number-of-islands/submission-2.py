class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows, cols = len(grid) , len(grid[0])
        directions = ((1,0), (-1,0), (0, 1), (0,-1))

        islands = 0
        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != '1':
                    continue
            
                islands += 1
                grid[row][col] = '0'
                stack = [(row, col)]

                while stack:
                    r, c = stack.pop()
                    
                    for dx, dy in directions:
                        nr, nc = r + dx, c + dy

                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':
                            grid[nr][nc] = '0'
                            stack.append((nr, nc))
        return islands
                            
                