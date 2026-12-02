class Solution:
    def countSubstrings(self, s: str) -> int:
        result = 0
        even = odd = 0

        def is_palindrome(l ,r):
            palindromes = 0
            while l >= 0 and r < len(s) and s[l] == s[r]:
                palindromes += 1
                l -= 1
                r += 1
            
            return palindromes
        
        for i in range(len(s)):
            odd += is_palindrome(i, i)

        for i in range(len(s)):
            even += is_palindrome(i, i + 1)
            
        result = even + odd
        return result
                
                

        