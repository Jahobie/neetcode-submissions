class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1

        max_area = min(heights[l], heights[r]) *  (r - l)
        while r > l :
            if heights[r] > heights[l]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
            
            current_area = min(heights[l], heights[r]) * (r - l)
            max_area = max(current_area, max_area)

        return max_area
        


        