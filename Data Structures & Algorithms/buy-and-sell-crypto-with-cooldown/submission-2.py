from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        @cache
        def dfs(i, can_buy):
            if i >= len(prices):
                return 0
            

            cooldown = dfs(i + 1, can_buy)
            if can_buy:
                buy = dfs(i+1, False) - prices[i]
                return max(buy,cooldown)
            else:
                sell = dfs(i + 2, True) + prices[i]
                return max(sell, cooldown)
            
        return dfs(0, True) 




            



            



        

        