class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    q.append([r,c])
            
        time = 0
        visit = set()
        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        while q and fresh > 0:
            time += 1
            for _ in range(len(q)):
                r,c = q.popleft()
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if 0 <= row < rows and 0 <= col < cols and grid[row][col] == 1 and (row,col) not in visit:
                        visit.add((row,col))
                        q.append([row,col])
                        fresh -= 1

        return time if fresh == 0 else -1
                
