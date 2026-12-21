class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        map = defaultdict(list)
        for n1,n2 in edges:
            map[n1].append(n2)
            map[n2].append(n1)
        visit = set()
        def dfs(root,preRoot):
            if root in visit: return False
            visit.add(root)
            for nei in map[root]:
                if nei == preRoot: continue
                if not dfs(nei,root): return False
            return True

        return dfs(0,-1) and len(visit) == n