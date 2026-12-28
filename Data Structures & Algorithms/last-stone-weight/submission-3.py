class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-stone for stone in stones]
        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            hvy1 = heapq.heappop(maxHeap)
            hvy2 = heapq.heappop(maxHeap)
            val = hvy1 - hvy2

            if val == 0:
                continue
            else:
                heapq.heappush(maxHeap, val)
        
        if maxHeap: return -maxHeap[0]
        else: return 0
        