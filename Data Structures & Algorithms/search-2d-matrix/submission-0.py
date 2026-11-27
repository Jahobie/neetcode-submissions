class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Dimensions of the matrix
        m, n = len(matrix), len(matrix[0])
        
        # Perform binary search on the flattened matrix
        left, right = 0, m * n - 1
        
        while left <= right:
            mid = (left + right) // 2
            mid_value = matrix[mid // n][mid % n]  # Map 1D index to 2D coordinates
            
            if mid_value == target:
                return True
            elif mid_value < target:
                left = mid + 1
            else:
                right = mid - 1
        
        return False
