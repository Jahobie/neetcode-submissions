from functools import cache
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        @cache
        def dfs(i, previous):

            if i >= len(nums):
                return 0
            
            if previous == -1 or nums[i] > nums[previous]:
                take = 1 + dfs(i + 1, i)
            else:
                take = 0

            skip = dfs(i+1 ,previous)

            return max(take,skip)

        return dfs(0,-1)






        