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
            visit.add(start)
            while q:
                for _ in range(len(q)):
                    n1,v1 = q.popleft()
                    if n1 == end: return v1
                    for n2, v2 in map[n1]:
                        if n2 not in visit:
                            visit.add(n2)
                            q.append([n2,v2*v1])
            return -1.0



        for a,b in queries:
            res.append(bfs(a,b))
        return res