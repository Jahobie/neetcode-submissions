class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums) - 1


        while l < r:
            m = (l+r) // 2

            if nums[r] < nums[l] and nums[r] < nums[m]:
                l = m + 1 

            if nums[r] < nums[l] and nums[r] > nums[m]:
                l = l + 1

            if nums[r] > nums[l]:
                r = m
            
        return nums[l]



        

        