class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dupSet = set()
        l = 0
        longest = 0

        for r in range(len(s)):
            while s[r] in dupSet:
                dupSet.remove(s[l])
                l += 1
            dupSet.add(s[r])
            longest = max(longest, r - l + 1)
        return longest






        