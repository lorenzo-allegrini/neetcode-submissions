class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = stones.copy()
        heapq.heapify(heap)
        
        while heap and len(heap) > 1:
            y,x = heapq.nlargest(2, heap)
            heap.remove(x)
            heap.remove(y)
            if x == y:
                heapq.heapify(heap)
            if x < y:
                heapq.heappush(heap, y-x)
                heapq.heapify(heap)
        if heap:
            return heap[0]
        else:
            return 0
        