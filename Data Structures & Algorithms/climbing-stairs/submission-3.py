class Solution:
    def climbStairs(self, n: int) -> int:

        def memoize(steps, cache):
            if steps >= n:
                return steps == n

            if steps in cache:
                return cache[steps]

            cache[steps] = memoize(steps+1, cache) + memoize(steps + 2, cache)
            return cache[steps]
        return memoize(0, {})



