'''
nums:   [2,-3,4,-2,2,1,-1,4]
prefix: [2, -1, 3, 1, , 3, 4, 3, 7]
postfix: [7 5 8 4 6 4 3 4]
'''

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = 0
        max_sum = nums[0]
        for num in nums:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)


        return max_sum


        