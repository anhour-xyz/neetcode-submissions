class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x:x[1])
        minHeap = []
        passenger = 0
        for curPass, start, end in trips:
            passenger += curPass
            while minHeap and start >= minHeap[0][0]:
                passenger -= heapq.heappop(minHeap)[1]
            
            if passenger > capacity: return False
            heapq.heappush(minHeap,[end,curPass])
        return True