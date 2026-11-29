class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        maxHeap = []
        for g in gifts:
            heapq.heappush(maxHeap,-g)
        for _ in range(k):
            n = -heapq.heappop(maxHeap)
            n = int(n ** 0.5)
            heapq.heappush(maxHeap,-n)  

        return -sum(maxHeap)