class Solution:
    def reorganizeString(self, s: str) -> str:
        map = defaultdict(int)
        for c in s:
            map[c] += 1
        maxHeap = []
        for key, val in map.items():
            heapq.heappush(maxHeap,[-val,key])
        res = ""
        pre = None

        while maxHeap or pre:
            if not maxHeap: return ""
            cnt, c = heapq.heappop(maxHeap)
            cnt += 1
            res += c
            if pre:
                heapq.heappush(maxHeap,pre)
                pre = None
            if cnt:
                pre = [cnt,c]
        return res
