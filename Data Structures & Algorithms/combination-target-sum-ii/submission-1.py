class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        result = []
        candidates.sort()

        def dfs(i, path, curr_sum):
            if curr_sum == target:
                result.append(path.copy())
                return
            if i == len(candidates) or curr_sum > target:
                return
            
            path.append(candidates[i])
            dfs(i+1, path, curr_sum + candidates[i])
            path.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i + 1, path, curr_sum)

        dfs(0, [], 0)
        return result
        