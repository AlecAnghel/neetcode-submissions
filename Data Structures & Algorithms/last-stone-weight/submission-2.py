class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxHeap = [-stone for stone in stones]

        heapq.heapify(maxHeap)

        while len(maxHeap) > 1:
            heav1 = heapq.heappop(maxHeap)
            heav2 = heapq.heappop(maxHeap)
            diff = heav1 - heav2
            if diff == 0:
                continue
            else:
                heapq.heappush(maxHeap, diff)
        
        if maxHeap:
            return -maxHeap[0]
        else:
            return 0

        