class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        map = defaultdict(list)
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i+1,len(points)):
                x2, y2 = points[j]
                dist = abs(x2-x1) + abs(y2-y1)
                map[i].append([j,dist])
                map[j].append([i,dist])

        minHeap = [[0,0]]
        visit = set()
        res = 0
        while len(visit) != len(points):
            c1,n1 = heapq.heappop(minHeap)
            if n1 in visit:
                continue
            res += c1
            visit.add(n1)
            for n2, c2 in map[n1]:
                if n2 not in visit:
                    heapq.heappush(minHeap,[c2,n2])
        return res 