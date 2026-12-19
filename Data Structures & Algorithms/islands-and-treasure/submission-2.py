class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()
        INF = 2147483647

        rs, cs = len(grid), len(grid[0])

        directions = [
            (-1, 0), # UP 
            (1, 0), # DOWN 
            (0, -1), # LEFT
            (0, 1) # RIGHT
        ] 

        # Setup the q for bfs 
        for i in range(rs):
            for j in range(cs):
                if grid[i][j] == 0:
                    q.append((i, j))

        while q:
            r, c = q.popleft()

            for dy, dx in directions:
                nr, nc = r + dy, c + dx
                if 0 <= nr < rs and 0 <= nc < cs and grid[nr][nc] == INF:
                    grid[nr][nc] = grid[r][c] + 1
                    q.append((r+dy, c+dx))
        
        

        
