class Solution:
    def climbStairs(self, n: int) -> int:
        
        def backtrack(steps):
            if steps >= n:
                return steps == n
            
            return backtrack(steps + 1) + backtrack(steps + 2)

        return backtrack(0)
