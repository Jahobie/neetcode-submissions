class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(r, c, visited):
            rows, cols = len(grid), len(grid[0])

            if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited or grid[r][c] == 0:
                return 0

            visited.add((r,c))
            area = 1

            area += dfs(r+1, c, visited)
            area += dfs(r-1, c, visited)
            area += dfs(r, c+1, visited)
            area += dfs(r, c-1, visited)
            
            return area
        
        visited = set()
        max_area = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c, visited))
        return max_area

        