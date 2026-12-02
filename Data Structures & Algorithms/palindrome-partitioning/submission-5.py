class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        partition = []

        def is_palindrome(l ,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        def dfs(i):
            if i >= len(s):
                result.append(partition.copy())
                return
            
            
            for j in range(i, len(s)):
                if is_palindrome(i, j):
                    partition.append(s[i: j + 1])
                    dfs(j + 1)
                    partition.pop()
        
        dfs(0)

        return result





        
        