'''
Was really stuck on this couldnt break it down at all

key observations I didnt fully realize:

1. theres a clear lower bound of capacity a ship must have max(weights)

2. Theres also a clear upper bound sum(weights)

3. key: For excample 1 bounds are 10 : 26. The key is that if I know any abritray capacity like 13 works, the capactiies above it will also work. And for any capacity x if it doesnt work then non of the capcaties below it can work

This clearly allows for binary search with lower and upperbound and a way to tell which side of the search space i can elinmiate.

we can tell if a capacity is valid if we iterate through the array, and keep adding weights until we are at capicity and stop if we go over. 

O(n) for collecting sum and max of weights

O(logn) for finding the capacity.

'''


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def is_valid_capacity(weights, capacity):
            load = 0
            ships = 1
            for w in weights:
                if load + w <= capacity: 
                    load += w
                else:
                    load = w
                    ships += 1
            if ships <= days:
                return True
            return False

            

        
        l,r = max(weights), sum(weights)

        while l < r:
            m = (l+r) // 2

            if is_valid_capacity(weights, m):
                r = m
            else:
                l = m + 1
            
        return l
                


        