class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        map = defaultdict(list)
        for a,b in edges:
            map[a].append(b)
            map[b].append(a)

        visit = set()

        def dfs(node,preRoot):
            if node in visit: return False
            visit.add(node)
            for nei in map[node]:
                if nei == preRoot: continue
                if not dfs(nei,node): return False
            return True

        return dfs(0,-1) and len(visit) == n