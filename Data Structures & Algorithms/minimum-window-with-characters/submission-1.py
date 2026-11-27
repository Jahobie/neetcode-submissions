from collections import Counter, defaultdict


'''
s = "OUZODYXAZV", t = "XYZ"
     l     r

     found = 1

s = "OUZODYXAZV", t = "XYZ"
     l      r

     found = 2

s = "OUZODYXAZV", t = "XYZ"
      l       r

     found = 4
     
     needs = [X: 1 Y: 1 Z: 1]
     contains[l:r] == [Z:2 Y: 1 X: 1] 


'''
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if t == "":
            return ""
        
        if len(s) < len(t):
            return ""

        
        needs = Counter(t)
        contains = defaultdict(int)
        found = 0
        best_length = float("inf")
        best_start = 0
        best_end = len(s) - 1

        l, r = 0, 0
        
        while r < len(s):
            entering = s[r]

            if entering in needs:
                contains[entering] += 1
            
                if needs[entering] == contains[entering]:
                    found += 1
            
            r += 1

            
            while found == len(needs):
                current_window = r - l
                
                if current_window < best_length:
                    best_start = l
                    best_length = current_window
                
                leaving = s[l]


                if leaving in needs:
                    if contains[leaving] == needs[leaving]:
                        found -= 1
                    contains[leaving] -= 1
                
                l += 1
        

        if best_length == float("inf"):
            return ""
        
        return s[best_start:best_start + best_length]

        
            
            
        



