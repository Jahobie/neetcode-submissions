'''
Last time tried to just force find a solution better than brute force simulation.

Shouldve broke problem down

each num can be upto 1000. So checking everey element is far too slow O(n^2)

If I start at an element and jump to another, how can i see if that next element can reach the end without simulating every jump?

if I knew that jumping to an element could reach the end it would be much faster

we can start from end of array and set that as the goal. As we iterate backwards, if the elements before goal can reach the goal we know arriving at that element is a valid solution so we can set that as new goal.

Loop terminates if we arrive to beginning of array and the goal is set to index 0.
'''


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)

        goal = n - 1

        for i in range(len(nums)-2, -1, -1):
            if nums[i] + i >= goal:
                goal = i 
        
        if goal == 0:
            return True
        return False
            



        