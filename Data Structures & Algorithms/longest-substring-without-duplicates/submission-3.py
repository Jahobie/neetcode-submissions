class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest_so_far = 1
        longest = 1
        l, r = 0, 1

        if len(s) < 2:
            return len(s)
        
        seen = {s[0]}
        while r < len(s) and l <= r:
            if s[r] not in seen:
                seen.add(s[r])
                r += 1
                longest = max(longest, r - l)
            else:
                seen.remove(s[l])
                l += 1

        return longest