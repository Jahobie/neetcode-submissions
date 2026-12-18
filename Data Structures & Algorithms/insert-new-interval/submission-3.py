class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        
        i = 0
        while i < len(intervals) and newInterval[0] > intervals[i][1]:
            res.append(intervals[i])
            i += 1
        
        while i < len(intervals) and newInterval[1] >= intervals[i][0]:
            nstart = min(intervals[i][0], newInterval[0])
            nend = max(intervals[i][1], newInterval[1])
            newInterval = [nstart, nend]
            i += 1
        
        res.append(newInterval)

        while i < len(intervals):
            res.append(intervals[i])
            i += 1
        
        return res


        