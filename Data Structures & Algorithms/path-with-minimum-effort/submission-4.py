class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        minHeap = [[0,heights[0][0],0,0]]
        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        visit = set()
        rows, cols = len(heights), len(heights[0])
        while minHeap:
            diff, pre, r, c = heapq.heappop(minHeap)
            if r == rows - 1 and c == cols - 1: return diff
            if (r,c) in visit: continue
            visit.add((r,c))
            for dr, dc in directions:
                row, col = r + dr, c + dc
                if 0 <= row < rows and 0 <= col < cols and (row,col) not in visit:
                    heapq.heappush(minHeap,[max(abs(heights[row][col] - pre), diff), heights[row][col], row, col])