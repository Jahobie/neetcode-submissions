class Solution:
    def longestPalindrome(self, s: str) -> str:
        result = ""

        for i in range(len(s)):
            l, r = i, i

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if (r - l - 1) > len(result):
                result = s[l  + 1: r]


        for i in range(len(s)):
            l, r = i, i + 1

            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1
            if (r - l - 1) > len(result):
                result = s[l  + 1: r]
        

        
        return result
        



        