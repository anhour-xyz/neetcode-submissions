class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        map = defaultdict(list)
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i+1,len(points)):
                x2, y2 = points[j]
                dist = abs(x1-x2) + abs(y1-y2)
                map[i].append([j,dist])
                map[j].append([i,dist])

        minHeap = [[0,0]]
        res = 0
        visit = set()
        while len(visit) != len(points):
            c1,n1 = heapq.heappop(minHeap)
            if n1 in visit: continue
            visit.add(n1)
            res += c1
            for n2, c2 in map[n1]:
                if n2 not in visit:
                    heapq.heappush(minHeap,[c2,n2])

        return res 

        