class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows, cols = len(grid), len(grid[0])
        visit = set()
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append([r,c])
                    visit.add((r,c))

        directions = [[-1,0],[1,0],[0,1],[0,-1]]
        step = 0
        while q:
            step += 1
            for _ in range(len(q)):
                r,c = q.popleft()
                for dr, dc in directions:
                    row, col = r + dr, c + dc
                    if 0 <= row < rows and 0 <= col < cols and grid[row][col] != -1 and (row,col) not in visit:
                        visit.add((row,col))
                        q.append([row,col])
                        grid[row][col] = step
                        

