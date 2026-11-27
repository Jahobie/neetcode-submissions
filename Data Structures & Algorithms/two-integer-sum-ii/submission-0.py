from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1  # Initialize two pointers

        while i < j:
            curr_sum = numbers[i] + numbers[j]

            if curr_sum < target:
                i += 1  # Move left pointer forward
            elif curr_sum > target:
                j -= 1  # Move right pointer backward
            else:
                return [i + 1, j + 1]  # 1-based indexing as required