class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(r, c, visited):
            rows = len(grid)
            cols = len(grid[0])
            

            if r < 0 or c < 0 or r>= rows or c >= cols:
                return

            if grid[r][c] == "0" or (r,c) in visited:
                return 
            
            visited.add((r, c))
                
            dfs( r+1, c, visited)
            dfs(r-1, c, visited)        
            dfs(r, c+1, visited)
            dfs(r, c-1, visited)
            
                
        
        num_islands = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == "1" and (r,c) not in visited:
                    dfs(r, c, visited)           # Run DFS to sink the island
                    num_islands += 1    # Count this as a new island

        return num_islands
        
        
            
            
