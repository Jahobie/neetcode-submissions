class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        c1 = Counter(ransomNote)
        c2 = Counter(magazine)


        for letter in ransomNote:
            if c1[letter] != c2[letter] and c1[letter] > c2[letter]:
                return False
            
        return True


        
        