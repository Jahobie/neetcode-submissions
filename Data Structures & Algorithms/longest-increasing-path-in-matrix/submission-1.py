

'''
Can use DFS to traverse either from every cell to an increas9ing cell or decreasing cell. return the max length of the path base case is 
if there is no more cells that are greater or less than if we do reverse.

We can store results in a cache

for example, [[5,5,3],[2,3,6],[1,1,1]]

matrix[r][c] == 3
cache[(r,c)] = dfs(r=1, c= 2) = 2 

This means that once we reach r,c we donbt have to dfs from it anymore we just pull from cache so that shrotens time comp considearbly.

It strores the max length of the path at that cell

cant dfs fromm every single cell because thats O(M^n * n^M) or something of that sort

I can moemoize each recursive call

'''
class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        
        longest = float("-inf")

        cache = {}
        def in_bounds(r, c):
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
                if in_bounds(r2,c2) and matrix[r][c] < matrix[r2][c2] :
                    path = max(path, 1 + dfs(r2, c2))
                cache[(r,c)] = path    
            return cache[(r,c)]
        
        for r in range(ROWS):
            for c in range(COLS):
                longest = max(longest, dfs(r, c))
          
        return longest
        







            



        