class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = stones.copy()
        heapq.heapify(heap)

        while len(heap) > 1:
            y,x = heapq.nlargest(2, heap)
            heap.remove(y)
            heap.remove(x)
            if x < y:
                heapq.heappush(heap, y-x)

        if len(heap) == 1:
            return heap[0]
        else:
            return 0