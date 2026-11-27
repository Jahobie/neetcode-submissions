class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        result = []


        def dfs(i,path, curr_sum):
            if curr_sum == target:
                result.append(path.copy())
                return
            if i >= len(nums) or curr_sum > target:
                return
            path.append(nums[i])
            dfs(i, path, curr_sum + nums[i])
            path.pop()
            dfs(i + 1, path, curr_sum)
        
        dfs(0, [], 0)
        return result
            
                



            

        




        