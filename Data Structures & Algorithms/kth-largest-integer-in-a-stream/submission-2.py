class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = []
        for num in nums:
            self.add(num)
        

    def add(self, val: int) -> int:
        self.heap.append(val)
        heapq.heapify(self.heap)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]