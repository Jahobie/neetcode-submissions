'''
n = 7



'''


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []
        def dfs(i, opening, close, parenthesis):

            if i == 2 * n:
                res.append(parenthesis)
                return
            
            if opening < n:
                dfs(i + 1, opening + 1, close, parenthesis + '(')
            
            if close < opening:
                dfs(i + 1, opening, close + 1, parenthesis + ')')
            

        dfs(0, 0, 0, "")
        return res

            

        
        
    

        