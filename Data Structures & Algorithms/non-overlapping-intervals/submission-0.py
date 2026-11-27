'''
What makes an interval overlapping:
 
1. end time of first interval = start time of next interval and < end time of next interval: start[l] == start[r] and start[l] < end[r]
2. end time of first interval is greater than start timne of next interval: end[l] > start[r]
3. ??? [1,3] [2, 3] 
        [1,3] [3, 4]

time comp for checking every end time is O(n) 
time comp for sorting is O(nlogn)

This only find number of overlapping need to find minimum intervals to remove


keeping running track of overlappiong intervals.

How?

[[1,2],[2,4],[1,4], [3, 4], [3, 5]]
[[1,2], [1,4], [2,4], [3,4], [3,5]]

keep hold of last end. If there is overlap with second interval we continue if not we update previous end with current intervals end

'''



class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key= lambda x: x[0])
        
        first, second = 0, 1
        removals = 0
        prevEnd = intervals[0][1]
        while second < len(intervals):
           s2, e2 = intervals[second]\
           
           if s2 >= prevEnd:
            prevEnd = e2
           else:
            removals += 1
            prevEnd = min(prevEnd, e2)
           
           first += 1
           second += 1
        
        return removals


            








        