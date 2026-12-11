class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        vals = [(x**2 + y**2, x,y) for [x,y] in points]
        heapq.heapify(vals)

        output = []
        while len(output) < k:
            a,b,c = heapq.heappop(vals)
            output.append([b,c])
        
        return output
        
