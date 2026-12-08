class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        cache = {}

        def in_bounds(r,c):
            if r >= ROWS or c >= COLS or r < 0 or c < 0:
                return False
            return True

        def dfs(r, c):

            if not in_bounds(r,c):
                return 0
            
            if (r,c) in cache:
                return cache[(r,c)]

            directions = [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]

            path = 1
            for r2, c2 in directions:
                if in_bounds(r2,c2) and matrix[r][c] < matrix[r2][c2]:
                    path = max(path, 1 + dfs(r2, c2)) 
                cache[(r,c)] = path
                
            return cache[(r,c)]

        longest = float("-inf")
        for r in range(ROWS):
            for c in range(COLS):
                longest = max(longest, dfs(r, c))
        
        return longest



        