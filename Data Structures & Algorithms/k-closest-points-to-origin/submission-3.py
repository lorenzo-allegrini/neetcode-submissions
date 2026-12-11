class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = [(x**2 + y**2, x, y) for x,y in points]
        heapq.heapify(heap)
        
        output = []
        for _ in range(k):
            a, b, c = heapq.heappop(heap)
            output.append([b,c])
        
        return output