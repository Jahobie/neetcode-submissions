class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def daysNeeded(weights, capacity):
            days = 1
            load = 0
            for w in weights:
                if w + load <= capacity:
                    load += w
                else:
                    days += 1
                    load = w
            return days

        
        min_cap = max(weights)
        max_cap = sum(weights)

        l, r = min_cap, max_cap

        while l < r:
            m = (l+r) // 2
            days_needed = daysNeeded(weights, m)
            if days_needed <= days:
                r = m
            else:
                l = m + 1
        
        return l
                
                








        