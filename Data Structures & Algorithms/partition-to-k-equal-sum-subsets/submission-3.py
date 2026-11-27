class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        nums.sort(key = lambda x: -x)
        total  = sum(nums)
        target = total // k
        
        if total % k != 0 or nums[0] > target:
            return False
        
        used = [False] * len(nums)
        def dfs(i, k_left, curr_sum):

            if k_left == 0:
                return True
            
            if curr_sum == target:
                return dfs(0, k_left - 1, 0)
            
            for x in range(i, len(nums)):
                if not used[x] and curr_sum + nums[x] <= target:
                    used[x] = True
                    if dfs(x + 1, k_left, curr_sum + nums[x]):
                        return True
                    used[x] = False
                    if curr_sum == 0:
                        break
            return False

        return dfs(0, k, 0)
            
