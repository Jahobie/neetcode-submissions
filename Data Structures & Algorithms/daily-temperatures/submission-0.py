class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res= [0] * len(temperatures)

        if len(temperatures) <= 1:
            return [0]
        
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                stackInd = stack.pop()
                res[stackInd] = i - stackInd
            stack.append(i)
            
        return res



        



        