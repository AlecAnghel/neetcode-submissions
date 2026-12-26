class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # use a max heap, pop k-1 elements, return kth element
        maxHeap = [-x for x in nums]
        heapq.heapify(maxHeap)

        while k > 1:
            heapq.heappop(maxHeap)
            k -= 1
        
        return -heapq.heappop(maxHeap)
        