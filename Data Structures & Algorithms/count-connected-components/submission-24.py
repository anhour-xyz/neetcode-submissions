class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visit = [False] * n
        res = 0
        map = defaultdict(list)
        for n1,n2 in edges:
            map[n1].append(n2)
            map[n2].append(n1)

        def dfs(i):
            visit[i] = True
            for nei in map[i]:
                if not visit[nei]:
                    dfs(nei)
            

        for i in range(n):
            if not visit[i]:
                dfs(i)
                res += 1
        return res