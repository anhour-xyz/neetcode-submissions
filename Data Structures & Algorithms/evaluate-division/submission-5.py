class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        map = defaultdict(list)
        for i in range(len(equations)):
            val = values[i]
            n1, n2 = equations[i]
            map[n1].append([n2,val])
            map[n2].append([n1,1/val])
        res = []

        def bfs(start,end):
            q = deque()
            if start not in map or end not in map: return -1.0
            q.append([start,1])
            visit = set()
            visit.add(start)
            while q:
                for _ in range(len(q)):
                    n,val = q.popleft()
                    if n == end: return val
                    for nei, value in map[n]:
                        if nei not in visit:
                            visit.add(nei)
                            q.append([nei,value * val])
            return -1.0



        for start, end in queries:
            res.append(bfs(start, end))

        return res