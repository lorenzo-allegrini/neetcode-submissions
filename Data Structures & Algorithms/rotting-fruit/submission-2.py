class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
                
        rows, cols = len(grid), len(grid[0])
        directions = ((1,0), (-1,0), (0,1), (0,-1))
        stack = deque()
        minutes = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 2:
                    stack.append((row, col, 0))
        
        time = 0
        while stack:
            r, c, time = stack.popleft()

            
            for dx, dy in directions:
                dr, dc = r + dx, c + dy

                if 0 <= dr < rows and 0 <= dc < cols and grid[dr][dc] == 1:
                    stack.append((dr, dc, time + 1))
                    grid[dr][dc] = 2
                      
        for row in range(rows):
            if 1 in set(grid[row]):
                return -1
        else:
            return time