class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)

        def has_cycle(prefix):
            mappings = [[] for _ in range(n + 1)]

            for x, y in prefix:
                mappings[x].append(y)
                mappings[y].append(x)

            visited = set()

            for start in range(1, n + 1):
                if start in visited:
                    continue

                visited.add(start)
                stack = [(start, None)]

                while stack:
                    current, parent = stack.pop()

                    for neighbor in mappings[current]:
                        if neighbor == parent:
                            continue

                        if neighbor in visited:
                            return True

                        visited.add(neighbor)
                        stack.append((neighbor, current))

            return False

        for i in range(1, n + 1):
            if has_cycle(edges[:i]):
                return edges[i - 1]

