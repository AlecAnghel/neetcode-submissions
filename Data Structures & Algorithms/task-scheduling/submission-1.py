class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # create a count of frequencies for all the letters
        count = {}

        for task in tasks:
            count[task] = count.get(task, 0) + 1
        
        # Create the maxHeap
        maxHeap = list(count.values())
        maxHeap = [-x for x in maxHeap]
        heapq.heapify(maxHeap)

        # intialize queue for idle time and time to resturn as res
        q = deque()
        time = 0

        while maxHeap or q:
            time += 1 # incrememnt the time/resut

            if maxHeap:
                freq = heapq.heappop(maxHeap)
                freq += 1
                if freq != 0:
                    q.append((freq, time + n))
            
            if q:
                if q[0][1] == time:
                    heapq.heappush(maxHeap, q.popleft()[0])
        
        return time