class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        mappings = {x : [] for x in range(n)}
        for x, y in edges:
            mappings[x].append(y)
            mappings[y].append(x)
        

        visited = set()

        stack = deque([(0, None)])

        while stack:
            current, parent = stack.pop()

            if current in visited:
                return False
            else:
                visited.add(current)
                    
            stack.extend((v, current) for v in mappings[current] if v != parent)
        if len(visited) != n:
            return False
        return True
        