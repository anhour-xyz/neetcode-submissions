class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda x:x[1])
        minHeap = []
        curPassenger = 0
        for passenger, start, end in trips:
            curPassenger += passenger
            while minHeap and start >= minHeap[0][0]:
                curPassenger -= heapq.heappop(minHeap)[1]
            if curPassenger > capacity:
                return False
            heapq.heappush(minHeap,[end,passenger])
        return True