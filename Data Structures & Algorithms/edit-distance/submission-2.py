from functools import cache
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        @cache
        def dfs(i, j):
            if i == len(word1):
                return len(word2) - j
            if j == len(word2):
                return len(word1) - i

            if word1[i] == word2[j]:
                return dfs(i + 1, j + 1)
            
            delete = 1 + dfs(i + 1, j)
            insert = 1 + dfs(i, j + 1)
            replace = 1 + dfs(i+1, j+1)
            return 1 + min(dfs(i + 1, j), dfs(i + 1, j + 1), dfs(i, j + 1))
            
        return dfs(0,0)
            



        