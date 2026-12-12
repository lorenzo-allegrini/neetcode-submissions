class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        mappings = {x : [] for x in range(n)}

        connected_comp = 1

        for x, y in edges:
            mappings[x].append(y)
            mappings[y].append(x)
        
        all_visited = set()

        for vertex, neighbours in mappings.items():
            if vertex in all_visited:
                continue
            visited = set()
            
            visited.add(vertex)
            all_visited.add(vertex)
            stack = deque()
            stack.append((vertex, neighbours))

            while stack:
                v, adjacent_vertices = stack.pop()

                for adj_vertex in adjacent_vertices:
                    if adj_vertex not in all_visited:
                        visited.add(adj_vertex)
                        all_visited.add(adj_vertex)
                        stack.append((adj_vertex, mappings[adj_vertex]))

            if not stack and len(all_visited) != n:
                connected_comp += 1

            if len(all_visited) == n:
                return connected_comp