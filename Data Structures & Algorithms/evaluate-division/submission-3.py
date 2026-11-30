class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        map = defaultdict(list)
        for i in range(len(equations)):
            n = values[i]
            a,b = equations[i]
            map[a].append([b,n])
            map[b].append([a,1/n])
        
        res = []

        def bfs(start,end):
            if start not in map or end not in map: return -1.0
            q = deque()
            q.append([start,1])
            visit = set()
            visit.add(0)
            while q:
                for _ in range(len(q)):
                    n,v = q.popleft()
                    if n == end: return v
                    for nei, val in map[n]:
                        if nei not in visit:
                            q.append([nei,v*val])
                            visit.add(nei)
            return -1.0


        for a,b in queries:
            res.append(bfs(a,b))
        return res