class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j = 0, len(heights) - 1
        total_max = 0

        while i < j:
            max_water = (j-i) * min(heights[j], heights[i])
            total_max = max(total_max, max_water)
            if heights[i] <= heights[j]:
                i += 1
            elif heights[i] >= heights[j]:
                j -= 1
                

        return total_max
        