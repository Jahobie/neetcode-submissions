from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_map = {}
        for num in nums:
            if num in num_map:
                return True  
            num_map[num] = 1
        return False  
