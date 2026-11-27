from functools import cache
class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        
        @cache
        def ways_to_reach(remain: int) -> int:
            if remain == 0:
                return 1
            if remain < 0:
                return 0
            return sum(ways_to_reach(remain - num) for num in nums)
        
        return ways_to_reach(target)
     