class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        maxHeap = []
        for g in gifts:
            heapq.heappush(maxHeap,-g)
        time = 0
        while time < k and maxHeap:
            time += 1
            n = heapq.heappop(maxHeap)
            n = -n
            n = int(n ** 0.5)
            if n:
                heapq.heappush(maxHeap,-n)  

        total = 0
        for n in maxHeap:
            total -= n
        return total