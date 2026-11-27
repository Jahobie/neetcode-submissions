'''
You are given an array of integers cost where cost[i] is the cost of taking a step from the ith floor of a staircase.

-each integer in array represents the cost of the step

After paying the cost, you can step to either the (i + 1)th floor or the (i + 2)th floor.

-can move one by 1 index or 2, after paying cost[i]

You may choose to start at the index 0 or the index 1 floor.
- can start at 0 or 1.


Return the minimum cost to reach the top of the staircase, i.e. just past the last index in cost.
- need to track which step we're at
-need to track how much we've spent to climb
-need to compare with starting at 0 or 1 and if we move 1 or 2 steps


Example: [1,2,1,2,1,1,1]

Brute force:
can start at index 0 or 1, check both cases

 actions at every cost[i]:  pay cost, move 1 step or 2 steps.
 Track current_cost: current_cost += cost[i]
backtrack -> dfs(i+1), dfs(i+2)

track  minimum cost:
min(dfs(i+1, current_cost + cost[i]), dfs(i+2, current_cost + cost[i])) 


'''



class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        cache = {}
        def dfs(i, cache):
            if i >= len(cost):
                return 0
            
            if i in cache:
                return cache[i]
            
            cache[i] = cost[i] + min( dfs(i+1, cache), dfs(i+2, cache))
            return cache[i]

        return min(dfs(0, cache), dfs(1, cache))


        