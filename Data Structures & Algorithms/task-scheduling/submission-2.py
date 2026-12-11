class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        heap = [-count for count in counts.values()]
        heapq.heapify(heap)

        time = 0
        queue = deque()
        
        while queue or heap:
            time += 1

            if not heap:
                time = queue[0][1]
            else:
                count = heapq.heappop(heap) + 1
                if count:
                    queue.append([count, time + n])
            
            if queue and queue[0][1] == time:
                a,b = queue.popleft()
                heapq.heappush(heap, a)
        
        return time
            


            