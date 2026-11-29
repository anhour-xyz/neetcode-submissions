class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        map = defaultdict(list)
        for n1, n2 in edges:
            map[n1].append(n2)
        check = False
        def dfs(n):
            visit.add(n)
            for nei in map[n]:
                if nei not in visit:
                    dfs(nei)
        
        for i in range(n):
            visit = set()
            dfs(i)
            if check == False and len(visit) == n: 
                check = True
                res = i
            elif check == True and len(visit) == n: return -1
        return -1 if check == False else res


        