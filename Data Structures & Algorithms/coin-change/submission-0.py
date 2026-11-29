from functools import cache
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int: 

        @cache
        def dfs(remaining):
            
            if remaining == 0:
                return 0
            
            if remaining < 0:
                return float("inf")
            
            result = float("inf")
            for c in coins:
                result = min(result, 1 + dfs(remaining - c))
        
            return result

        result = dfs(amount)
        return result if result != float("inf") else -1









        