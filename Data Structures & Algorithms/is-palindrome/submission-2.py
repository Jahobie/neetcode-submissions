class Solution:
    def isPalindrome(self, s: str) -> bool:
        letters = []
        for c in s:
            if  c.isalnum():
                letters.append(c.lower())
         
        letters  =  "".join(letters)

        l1, l2 = 0, len(letters) - 1
        
        while l1 < l2:
            if letters[l1] != letters[l2]:
                return False
            else:
                l1 +=1
                l2-=1
            


        return True

        