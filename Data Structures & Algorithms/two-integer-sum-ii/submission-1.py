from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        result = [0] * 2
        i = 0
        j = len(numbers) - 1

        while i < j:
            curr_sum = numbers[i] + numbers[j]
            if target > curr_sum:
                i += 1
            elif target < curr_sum:
                j -= 1
            else:
                result[0] = i+1
                result[1] = j+1
                return result
 