class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        rs, cs = len(grid), len(grid[0])
        fresh, time = 0, 0
        q = deque()

        directions = [
            (-1, 0),  # Up
            (1, 0),   # Down
            (0, -1),  # Left
            (0, 1)    # Right
        ]

        for i in range(rs):
            for j in range(cs):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i, j))

        while fresh > 0:
            if not q:
                return -1
            for i in range(len(q)):
                r, c = q.popleft()

                for dy, dx in directions:
                    nr, nc = r + dy, c + dx
                    if 0 <= nr < rs and 0 <= nc < cs and grid[nr][nc] == 1:
                        q.append((nr, nc))
                        grid[nr][nc] = 2
                        fresh -= 1
            time += 1
        
        return time


