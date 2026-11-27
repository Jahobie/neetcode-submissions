class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1_counts = Counter(s1)
        k  = len(s1)

        for i in range(len(s2 ) - k +1):
            current_window = s2[i: i +k]
            if Counter(current_window) == s1_counts:
                return True
        
        return False





          
        