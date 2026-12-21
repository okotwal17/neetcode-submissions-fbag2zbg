class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        #Counting number of each tasks
        counts = {}
        for task in tasks:
            counts[task] = 1 + counts.get(task, 0)
        #Filling up the heap
        heap = []
        for k, v in counts.items():
            heapq.heappush(heap,-v)
        #Creating q and then doing rest of probelm
        q = deque()
        cycles = 0
        while heap or q:
            cycles += 1
            while q and q[0][0] == cycles:
                newEntry = q[0][1]
                q.popleft()
                heapq.heappush(heap, newEntry)
            if heap:
                remaining = heapq.heappop(heap)
                if remaining + 1:
                    q.append((cycles + n + 1, remaining + 1))
        return cycles
