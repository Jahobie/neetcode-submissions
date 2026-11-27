class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = [row[:] for row in matrix]

        for r in range(len(matrix)):
            running_sum = 0

            for c in range(len(matrix[0])):
                running_sum += matrix[r][c]
                above = self.matrix[r - 1][c] if r > 0 else 0

                self.matrix[r][c] = running_sum + above




        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        result = self.matrix[row2][col2]

        if row1 > 0:
            result -= self.matrix[row1 - 1][col2]  # Above

        if col1 > 0:
            result -= self.matrix[row2][col1 - 1]  # Left

        if row1 > 0 and col1 > 0:
            result += self.matrix[row1 - 1][col1 - 1]  # Overlap

        return result

                



        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)