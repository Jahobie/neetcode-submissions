class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        def dfs(r, c, visited):


            if (r,c) in visited or r >= rows or c >= cols or r < 0 or c < 0 or grid[r][c] == 0:
                return 0
            
            visited.add((r,c))
            
            directions = [(0,1), (1,0), (0, -1), (-1,0)]
            area = 1
            for dr, dc in directions:
                area += dfs(r + dr, c + dc, visited)
            
            return area
            
        visited = set()
        max_area = 0
        for r in range(rows):
            for c in range(cols):
                if (r,c) not in visited and grid[r][c] == 1:
                    max_area = max(max_area, dfs(r, c, visited))
        return max_area

                


            



        