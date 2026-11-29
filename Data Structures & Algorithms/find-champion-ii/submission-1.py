class Solution:
    def findChampion(self, n: int, edges: List[List[int]]) -> int:
        map = defaultdict(int)
        for a,b in edges:
            map[b] += 1
        res = []
        for i in range(n):
            if i not in map: res.append(i)
        return res[0] if len(res) == 1 else -1