class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        result = []
        
        for i in range(len(intervals)):

            start, end = intervals[i]

            if not result or result[-1][1] < start:
                result.append([start, end])

            last_start,last_end = result[-1]
            
            if start > last_start and end < last_end:
                merged = [last_start, last_end]
                result.pop()
                result.append(merged)

            elif end > last_end:
                merged = [last_start, end]
                result.pop()
                result.append(merged)
            
        
        return result