class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        def dfs(r, c, visited):
            ROWS, COLS = len(grid), len(grid[0])
            #check bounds
            if r < 0 or c < 0 or r >= ROWS or c >= COLS:
                return
            #check in visited
            if (r,c) in visited or grid[r][c] == "0":
                return
            
            directions = [
                [0, -1],
                [0,1],
                [-1, 0],
                [1,0],
            ]

            visited.add((r,c))
            for dr, dc in directions:
                dfs(r+dr, c + dc, visited)

        visited = set()
        num_islands = 0

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if (r,c) not in visited and grid[r][c] == "1":
                    dfs(r,c, visited)
                    num_islands += 1 

        return num_islands