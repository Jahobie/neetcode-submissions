'''
at every step i, I need to check all possiblitties i + 2, i + 3 etc of non adjacent houses and return the maximum. Then repeat

base case? i is at the last element i == len(nums), what to do once we reach base case? return maximum im assuming since we're finally at end

how do I go through tree of every adjacent element?

dfs(i + 2)? for loop? 


i think I want to go to (i + 2) in first example this will be 3, then i + 2 from 3 and return

this can later be cached dfs(i) to not repeat work top down

but how do i ensure when returning back, i also explore all other possibilies like i + 3, 4 etc?


'''
from functools import lru_cache
class Solution:
    def rob(self, nums: List[int]) -> int:
        result = float("-inf")
        @lru_cache
        def dfs(i):
            
            if i >= len(nums):
                return 0 

            
            return max(dfs(i+1), dfs(i + 2) + nums[i])

        return dfs(0)        

            





    

        

        

            

        
        