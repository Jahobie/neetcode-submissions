class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        curr_part = []



        def dfs(i):

            if i >= len(s):
                result.append(curr_part.copy())
                return 
            
            for j in range(i, len(s)):
                if self.isPali(s, i, j):
                    curr_part.append(s[i:j+1])
                    dfs(j+1)
                    curr_part.pop()


        dfs(0)
        return result


    def isPali(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l = l + 1
            r = r - 1
        return True        



            
             





            

        

                    
            



        