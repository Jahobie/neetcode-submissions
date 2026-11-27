from functools import lru_cache


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        @lru_cache
        def dfs(i):
            
            if i == len(s):
                return True

            for word in wordDict:
                end = i + len(word)

                if end <= len(s) and s[i:end] == word:
                    if dfs(end):
                        return True

            
            return False
        
        return dfs(0)

        