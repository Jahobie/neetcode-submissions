
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = 0
        max_sub = nums[0]

        for num in nums:
            if current_sum < 0:
                current_sum = 0
            current_sum += num
            max_sub = max(max_sub, current_sum)
        return max_sub



