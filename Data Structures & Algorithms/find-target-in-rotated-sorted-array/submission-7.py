'''
Possible cases:

1. m is less than r  or target [1,2,3,4,5,6]
2. m > r or target 
3. [4, 5, 6, 1, 2, 3] m = 1 target = 6

[3,4,5,6,7,1,2]

'''

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l+r) //2
            
            if nums[m] == target:
                return m
            
            if nums[l] <= nums[m]:
                
                if nums[l] <= target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
               
                if nums[m] < target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        return -1 




        