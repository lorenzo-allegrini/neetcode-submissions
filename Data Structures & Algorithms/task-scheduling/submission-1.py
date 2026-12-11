from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counts = Counter(tasks)
        most = max(counts.values())
        tied = sum(count == most for count in counts.values())

        return max(len(tasks), (most - 1) * (n + 1) + tied)
        