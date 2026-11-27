class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:

        if grid[0][0] == 1:
            return -1

        def bfs(grid):
            ROWS, COLS = len(grid), len(grid[0])
            queue = deque()
            visited = set()

            queue.append((0,0))
            visited.add((0,0))

            length = 1
            while queue:
                for i in range(len(queue)):
                    r, c = queue.popleft()
                    if r == ROWS-1 and c == COLS-1:
                        return length
                
                    neighbors = [[0, -1], [-1, 0], [1, 0], [0, 1], [1,1], [-1,1], [1,-1], [-1,-1]]
                    for dr, dc in neighbors:
                        if r + dr == ROWS or c + dc == COLS or min(r+dr, c + dc) < 0 or (r+dr, c+dc) in visited or grid[r+dr][c+dc] == 1:
                            continue
                        
                        queue.append((r+dr, c+dc))
                        visited.add((r+dr, c+dc))
                length += 1

        return bfs(grid) or -1

        
        