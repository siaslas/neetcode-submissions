class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        def dfs(row, col, ocean):
            ocean.add((row, col))
            stk = [(row, col)]

            directions = [
                (-1, 0),  # Up
                (1, 0),   # Down
                (0, -1),  # Left
                (0, 1)    # Right
            ]            

            while stk:
                row, col = stk.pop()

                for dx, dy in directions:
                    nr, nc = row + dy, col + dx
                    if 0 <= nr < rs and 0 <= nc < cs and (nr, nc) not in ocean and heights[nr][nc] >= heights[row][col]:
                        ocean.add((nr, nc))
                        stk.append((nr, nc))
                

        p, a = set(), set()
        
        rs, cs = len(heights), len(heights[0])

        # add the top right and bottom left corners, they border both oceans
        p.add((rs-1, 0))
        a.add((0, cs-1))

        for c in range(cs):
            dfs(0, c, p)
            dfs(rs-1, c, a)
        for r in range(rs):
            dfs(r, 0, p)
            dfs(r, cs-1, a)

        return [list(cell) for cell in p & a]


