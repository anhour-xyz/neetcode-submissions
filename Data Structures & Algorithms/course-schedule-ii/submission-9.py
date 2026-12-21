class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        preMap = defaultdict(list)
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        visit = set()
        cycle = set()
        res = []
        def dfs(crs):
            if crs in cycle: return False
            if crs in visit: return True
            cycle.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            visit.add(crs)
            cycle.remove(crs)
            res.append(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs): return []
        return res 