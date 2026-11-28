from functools import cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def dfs(r, c):

            if r >= m or c >= n:
                return 0
            
            if r == m - 1 and c == n - 1:
                return 1
            
            directions = [(1, 0), (0, 1)]

            paths = 0
            for dr, dc in directions:
                paths += dfs(r + dr, c + dc)

            return paths
        return dfs(0, 0)