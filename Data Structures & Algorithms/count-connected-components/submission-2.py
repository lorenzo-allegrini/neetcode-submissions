class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        mappings = {vertex: [] for vertex in range(n)}

        for x, y in edges:
            mappings[x].append(y)
            mappings[y].append(x)

        visited = set()
        connected_comp = 0

        for vertex in mappings:
            if vertex in visited:
                continue

            connected_comp += 1
            visited.add(vertex)
            stack = [vertex]

            while stack:
                current = stack.pop()
                for neighbour in mappings[current]:
                    if neighbour not in visited:
                        visited.add(neighbour)
                        stack.append(neighbour)

        return connected_comp