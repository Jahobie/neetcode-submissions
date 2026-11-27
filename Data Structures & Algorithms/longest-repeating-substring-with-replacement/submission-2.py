'''
ABABABABAA  k = 2
output = 6 ABABAAAAAA

Try sliding window of size k

ABABABABAA
i     j

if s[i] != s[j]
i+= 1


ABABABABAA
   i  j

elif s[i] == s[j] and j-i < k
longest_so_far += 
'''
  

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0,0 
        count = {}

        res = 0
        while r < len(s):
            window_length = (r - l) + 1
 
            if s[r] not in count:
                count[s[r]] = 1
            else:
                count[s[r]] += 1
            
            if window_length - max(count.values()) <= k:
                res = window_length
            else:
                count[s[l]] -= 1
                l += 1
            r += 1
        return res




        
        