class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        h_map = {}
        index = 0


        for i in range(len(nums)):
            h_map[nums[i]] = i

        
        for i in range(len(nums)):
            if target - nums[i] in h_map and i != h_map.get(target-nums[i]) :
                return [i, h_map.get(target-nums[i])]

            

            
        