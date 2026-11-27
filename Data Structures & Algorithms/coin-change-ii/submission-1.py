class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        cache = {}
        def dfs(i, amount_so_far):
            if i == len(coins):
                return 0
            
            if amount_so_far == amount:
                return 1
            
            if amount_so_far > amount:
                return 0

            if (i, amount_so_far) in cache:
                return cache[(i, amount_so_far)]
            
            cache[(i, amount_so_far)] = dfs(i, amount_so_far + coins[i]) + dfs(i+1, amount_so_far) 
            return dfs(i, amount_so_far + coins[i]) + dfs(i+1, amount_so_far) 
        return dfs(0,0,)


