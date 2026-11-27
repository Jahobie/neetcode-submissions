'''
1. go through each letter in board until we get to a letter thats in word. 

2. Recurse form that letter up, down, left, right if letter in word continue else break the loop return false

3. if we are at len(word) and the running str is = word return True (base case)

'''

class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        
        def dfs(i, r, c, visited):

            if i == len(word):
                return True
            
            if r >= len(board) or c >= len(board[0]) or r < 0 or c < 0:
                return False
             
            if board[r][c] != word[i] or i > len(word) or (r,c) in visited:
                return False
            
            visited.add((r,c))

            directions = [(1,0), (0,1), (-1,0), (0,-1)]
            for dr, dc in directions:
                if dfs(i + 1, r + dr, c + dc, visited):
                    return True
            
            visited.remove((r,c))
            return False
        


        for r in range(len(board)):
            for c in range(len(board[0])):
                if board[r][c] == word[0]:
                    if dfs(0, r, c, set()):
                        return True
        
        return False
        