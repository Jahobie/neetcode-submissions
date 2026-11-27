class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()

        smallest, second_smallest = nums[0], nums[1]        
        largest, second_largest = nums[-1], nums[-2]

        max_difference = (largest * second_largest) - (smallest * second_smallest)
        return max_difference