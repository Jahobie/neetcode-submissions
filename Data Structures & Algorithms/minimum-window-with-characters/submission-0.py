'''

XYZ

needs = {
X: 1
Y: 1
Z: 1
}

OUZODYXAZV
contains = {
X: 0
Y: 0
Z: 0

}

'''
from collections import Counter, defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        
        if len(s) < len(t):
            return ""
        
        l, r = 0, 0
        
        needs = Counter(t)
        contains = defaultdict(int)
        formed = 0
        best_length = float("inf")
        best_start = 0

        while r < len(s):
            entering = s[r]

            if entering in needs:
                contains[entering] += 1

                if contains[entering] == needs[entering]:
                    formed += 1
            r += 1

        
            while formed == len(needs):
                current_length = r - l
                if current_length <  best_length:
                    best_start = l
                    best_length = current_length
                
                leaving = s[l]
                
                if leaving in needs:
                    if contains[leaving] == needs[leaving]:
                        formed -= 1
                    
                    contains[leaving] -= 1

                l += 1

            

        if best_length == float("inf"):
            return ""
        
        return s[best_start:best_start + best_length]











        