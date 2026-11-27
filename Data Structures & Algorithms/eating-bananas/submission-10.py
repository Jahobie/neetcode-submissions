from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_pile = max(piles)
        l, r = 1, max_pile

        while l < r:
            m = (l+r) // 2

            
            time = sum((pile + m - 1) // m for pile in piles)

            if time > h:
                l = m + 1
            if time < h or time == h:
                r = m


            
        return l
                 






        
        
        