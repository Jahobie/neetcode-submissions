class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        cols = set()
        pos_diag = set()
        neg_diag = set()

        board = [['.'] * n for _ in range(n)]
        def dfs(r):

            if r == n:
                return res.append(["".join(row) for row in board])

            for c in range(n):

                if c in cols or r + c in pos_diag or r-c in neg_diag:
                    continue

                board[r][c] = 'Q'
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                
                dfs(r + 1)

                board[r][c] = '.'
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)

        dfs(0)
        return res









        