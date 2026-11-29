class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        ROWS, COLS = m, n
        cache = [[-1] * n for _ in range(m)]
        def dfs(r, c):

            if r == m - 1 and c == n - 1:
                return 1
            
            if r >= ROWS or c >= COLS:
                return 0

            if cache[r][c] != -1:
                return cache[r][c]
            
            directions = [(1, 0), (0, 1)]
            
            paths = 0
            for dr, dc in directions:
                paths += dfs(r + dr, c + dc)
                cache[r][c] = paths
            return cache[r][c]
        
        return dfs(0, 0) 

        