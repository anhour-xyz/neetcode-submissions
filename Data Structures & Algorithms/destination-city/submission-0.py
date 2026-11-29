from collections import defaultdict
class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        city = set()
        out_degree = defaultdict(int)
        for start, end in paths:
            out_degree[start] += 1
            city.add(start)
            city.add(end)

        for c in city:
            if c not in out_degree: return c
