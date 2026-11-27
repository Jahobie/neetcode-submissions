'''
[[1,2],[2,4],[1,4], [3,5], [4,5]]

What makes a interval overlap?

In sorted array:

interval1[end] > interval2[start]
[1,2] , [1,4]

interval1[start] > interval2[start]


We need minimum number of intervals you need to remove to make the rest of the intervals non-overlapping.

how to track intervals that overlap multiple other intervals?

[1,2], [1,4], [2,4]


We can compare [1,2] and [1,4] and see they overlap or not.

What do we do if they do?
- need to compare second interval to third interval. But how do we know to drop the [1,4] and not the [2,4]? 
- Can we store the overlapping interval with the greater end time? 
- if we store [1,4] as previous itnerval what can we do with it?  


what do we do if they dont?
Maybe store [1,2] as previous interval?
- if we store previous end as 2 from the [1,2] and we get to [1,4] and [2,4] we can see that they overlap. we know we just need to remove the 1,4 becausye previous end = start of interval2 ([2,4]). Therefore we increment the removals by 1

'''


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        
        intervals.sort(key=lambda x: x[0])
        prevEnd = intervals[0][1]
        removals = 0

        
        for start, end in intervals[1:]:
            if start < prevEnd:
                removals += 1
                prevEnd = min(prevEnd, end)
            
            else:
                prevEnd = end
        
        return removals
                

'''
Why this works.
If there is an overlap what do we want to do:

We want to remove the overlapping itnerval. To ensure we remove the interval that will overlap others in the future,
we know that since we sorted we can keep the interval with the smallest end because keeping the smaller end means its a shorter interval and due to the sort the start time of next interval will more likely be larger. 

If theres no overlap,

We just move prevEnd to the end of next interval

'''

            


            
            

        