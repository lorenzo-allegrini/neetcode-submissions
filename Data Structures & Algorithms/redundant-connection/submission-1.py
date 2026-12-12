class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)
        neighbors = [[] for _ in range(n + 1)]
        degree = [0] * (n + 1)

        for x, y in edges:
            neighbors[x].append(y)
            neighbors[y].append(x)
            degree[x] += 1
            degree[y] += 1

        leaves = deque(node for node in range(1, n + 1) if degree[node] == 1)

        while leaves:
            leaf = leaves.popleft()
            degree[leaf] = 0

            for neighbor in neighbors[leaf]:
                if degree[neighbor] == 0:
                    continue

                degree[neighbor] -= 1
                if degree[neighbor] == 1:
                    leaves.append(neighbor)

        for x, y in reversed(edges):
            if degree[x] == 2 and degree[y] == 2:
                return [x, y]