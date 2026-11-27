class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        result = []
        
        for i in range(len(intervals)):

            start, end = intervals[i]

            if not result or result[-1][1] < start:
                result.append([start, end])

            else:
                result[-1][1] = max(result[-1][1], end)
            
        
        return result