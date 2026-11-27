class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        '''
        1. Find first rotten fruit
        2. add to queue and rotten (set)
        3. while queue, pop from queue
        4. check adjacent fruit, if not in rotten incremement minutes
        5. add neighbors to queue and rotten
        6.repeat 3-5 until all fruit is rotten else return -1


        '''
        ROWS,COLS = len(grid), len(grid[0])
        queue = deque()
        rotten = set()
        fresh = 0
        minutes = 0
        
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    queue.append((r,c))
                    rotten.add((r,c))


        while fresh > 0 and queue:
                for i in range(len(queue)):
                    r,c = queue.popleft()
                    neighbors = [[0,1], [1,0], [-1,0], [0,-1]]
                    for dr, dc in neighbors:
                        if r + dr == ROWS or c + dc == COLS or min(r+dr, c + dc) < 0 or (r+dr, c+dc) in rotten:
                            continue
                        if grid[r+dr][c+dc] == 1:
                            queue.append((r+dr, c+dc))
                            rotten.add((r+dr, c+dc))
                            fresh -= 1
                minutes += 1

        return minutes if fresh == 0 else -1

        
        