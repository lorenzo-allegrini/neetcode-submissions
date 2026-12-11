class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        rows, cols = len(heights), len(heights[0])
        directions = ((1,0), (-1,0), (0,1), (0,-1))
        pacific = deque()
        atlantic = deque()


        for row in range(rows):
            for col in range(cols):
                if row == 0 or col == 0:
                    pacific.append((row,col))
        
                if row == rows - 1 or col == cols - 1:
                    atlantic.append((row, col))


        atlantic_visited = set(atlantic)
        pacific_visited = set(pacific)

        while pacific or atlantic:
            if pacific:
                r, c = pacific.popleft()
                
                for dx, dy in directions:
                    dr, dc = r + dx, c + dy

                    if 0 <= dr < rows and 0 <= dc < cols and heights[dr][dc] >= heights[r][c] and (dr, dc) not in pacific_visited:
                        pacific.append((dr, dc))
                        pacific_visited.add((dr, dc))


            if atlantic:
                r, c = atlantic.popleft()
                
                for dx, dy in directions:
                    dr, dc = r + dx, c + dy

                    if 0 <= dr < rows and 0 <= dc < cols and heights[dr][dc] >= heights[r][c] and (dr, dc) not in atlantic_visited:
                        atlantic.append((dr, dc))
                        atlantic_visited.add((dr, dc))
                    
        return list(atlantic_visited & pacific_visited)


        