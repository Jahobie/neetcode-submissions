'''
You are given an integer array nums where nums[i] represents the amount of money the ith house has. 
The houses are arranged in a straight line, i.e. the ith house is the neighbor of the (i-1)th and (i+1)th house.
- order matters cant sort



you cannot rob two adjacent houses
- for every house i cannot take from house[i-1] or house[i+1]

Return the maximum amount of money you can rob without alerting the police.
-find max in adjacent houses
-keep track of current maximum and update 
- 1 <= nums.length <= 100 no negative numbers


1,1,3,3
cant do 1 + 1 or 3 +3

1+3 = 4

0 1 2 3
1 1 3 3 

- at every house, if adjacent to previous included house, add the house. 
-ends when no more adjacent houses are in bounds

- every house i, max += rob(house[i]). rob: total = house[i]  + house[i+2] if i+2 < len(nums) else: return house(i+1)
- base case: if i >= len(nums) return max

'''




class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def dfs(i, cache):
            if i >= len(nums):
                return 0

            if  i in cache:
                return cache[i]   
            
            rob_current = nums[i] + dfs(i+2, cache)
            skip_current = dfs(i+1, cache)

            cache[i] =  max(rob_current, skip_current)
            return cache[i]
        
        return dfs(0, {})

        

            

        
        