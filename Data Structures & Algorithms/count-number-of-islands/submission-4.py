class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c, visited):
            if (r,c) in visited or r >= ROWS or c >= COLS or r < 0 or c < 0 or grid[r][c] == "0":
                return 0
            
            visited.add((r,c))
            directions = [(0,1), (1,0), (0,-1), (-1,0)]
            for dr, dc in directions:
                dfs(r+dr, c+dc, visited)
            return 1
            
        visited = set()
        num_islands = 0
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and grid[r][c] == "1":
                    dfs(r,c, visited)
                    num_islands += 1
        return num_islands




        
      