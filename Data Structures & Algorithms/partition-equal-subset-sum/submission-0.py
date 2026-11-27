class Solution:
    def canPartition(self, nums: List[int]) -> bool:

        '''
        at each number, we want to add to subset or not add it
        if we add it we want to keep track of subset sum and if there is another unique subset with same sum we can return tru
        if we dont add it to current subset we skip it. 

        how to track duplicate subsets?

        how to track if subset sums are same?

    
        '''

        total = sum(nums)

        if total %2  != 0:
            return False

        target =  total // 2

        def dfs(i, current_sum):
            if current_sum == target:
                return True
            if current_sum > target or  i >= len(nums):
                return False

            return dfs(i +1, current_sum + nums[i]) or dfs(i+1, current_sum)

        return dfs(0,0)


