class Solution:
    def canJump(self, nums: List[int]) -> list:
        
        n = len(nums)
        goal = n - 1

        for i in range(len(nums) - 2, - 1, -1):
            if goal - i <= nums[i]:
                goal = i
            
        if goal == 0:
            return True
        return False






            

        


        