class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        Rows, Cols = len(matrix), len(matrix[0])

        top, bottom = 0, Rows - 1
        while top <= bottom:
            middle_row = (top + bottom) // 2
            if target > matrix[middle_row][-1]:
                top = middle_row + 1
            elif target < matrix[middle_row][0]:
                bottom = middle_row - 1
            else:
                break

        if not top <= bottom:
            return False
            
        row = (top + bottom) // 2
        left, right = 0, Cols - 1
        while left <= right:
            middle = (right + left) // 2
            if target < matrix[row][middle]:
                right = middle - 1
            elif target > matrix[row][middle]:
                left = middle + 1
            else:
                return True
        return False







