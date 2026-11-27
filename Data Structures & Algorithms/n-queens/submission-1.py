class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []
        
        if n == 2:
            return []
        
        if n == 1:
            return [['Q']]
        
        board = [['.'] * n for _ in range(n)]
        cols = set()
        pos_diag = set()
        neg_diag = set()

        
        def dfs(r):

            if r == n:
                res.append([''.join(row) for row in board])
                return
            
            
            for c in range(n):
                    
                if c in cols or r + c in pos_diag or r - c in neg_diag:
                    continue
                
                cols.add(c)
                pos_diag.add(r + c)
                neg_diag.add(r - c)
                board[r][c] = 'Q'
                
                dfs(r + 1)

                board[r][c] = '.'
                cols.remove(c)
                pos_diag.remove(r + c)
                neg_diag.remove(r - c)
            
        dfs(0)
        return res






        