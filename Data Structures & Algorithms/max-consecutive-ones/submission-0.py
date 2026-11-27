class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        longest = float('-inf')
        streak = 0
        for num in nums:
            if num != 1:
                longest = max(longest,streak)
                streak = 0
            if num == 1:
                streak += 1
        return max(longest,streak)
        
        