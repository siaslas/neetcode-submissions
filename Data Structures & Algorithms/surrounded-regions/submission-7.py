class Solution:
    def solve(self, board: List[List[str]]) -> None:

        def dfs(r, c):
            for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dy, c + dx
                if 0 <= nr < rs and 0 <= nc < cs and board[nr][nc] == 'O':
                    board[nr][nc] = 'T'
                    dfs(nr, nc) 


        rs, cs = len(board), len(board[0])

        for c in range(cs):
            if board[0][c] == 'O':
                board[0][c] = 'T'
                dfs(0, c)
            if board[rs-1][c] == 'O':
                board[rs-1][c] = 'T'
                dfs(rs-1, c)
        for r in range(rs):
            if board[r][0] == 'O':
                board[r][0] = 'T'
                dfs(r, 0)
            if board[r][cs-1] == 'O':
                board[r][cs-1] = 'T'
                dfs(r, cs-1)
        
        for r in range(rs):
            for c in range(cs):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'
