class Solution:
    def minReorder(self, n: int, connections: List[List[int]]) -> int:
        map = defaultdict(list)
        for start, end in connections:
            map[start].append([end,1])
            map[end].append([start,-1])

        q = deque()
        q.append(0)
        visit = set()
        visit.add(0)
        res = 0
        while q:
            for _ in range(len(q)):
                i = q.popleft()
                for nei,val in map[i]:
                    if nei not in visit:
                        if val == 1:
                            res += 1
                        q.append(nei)
                        visit.add(nei)

        return res