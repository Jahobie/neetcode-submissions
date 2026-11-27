class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        def dfs(r, c, visited):
            rows = len(grid)
            cols = len(grid[0])
            
            

            if r < 0 or c < 0 or r >= rows or c >= cols:
                return 0
            
            if grid[r][c] == 0 or (r,c) in visited:
                return 0
            
            visited.add((r,c))
            
            area = 1
            area +=dfs(r+1, c, visited)
            area += dfs(r-1, c, visited)
            area += dfs(r, c+1, visited)
            area += dfs(r, c-1, visited)
            return area


            


        
        best = 0
        area = 0
        visited = set()
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1 and (r,c) not in visited:
                    area = dfs(r, c, visited)
                    if area > best:
                        best = area
                    

                    
                    
                    
        return best




        