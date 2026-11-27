class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        curr_max = nums[0]
        curr_min = nums[0]
        max_product = nums[0]


        for num in nums[1:]:
            prev_min = curr_min
            prev_max = curr_max

            curr_max = max(num, prev_max * num, num *  prev_min)
            curr_min = min(num, prev_max * num, num * prev_min)

            max_product = max(max_product, curr_max)
        
        return max_product
        
        