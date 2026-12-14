'''
intervals[i] = [left_i, right_i]

The result of query[j] is the length of the shortest interval i such that left_i <= queries[j] <= right_i

Return an array output where output[j] is the result of query[j].
if no such interval exists, the result of this query is -1.

Input: intervals = [[1,3],[2,3],[3,7],[6,6]], queries = [2,3,1,7,6,8]

Output: [2,2,3,5,1,-1]


constraints are large

[[1,3],[2,3]] queries = [2,3]

how would i solve this?

I would keep a pointer to the current interval start and end time then go through queries and if queries[j] < end time, get the legnth of the interval, right - left + 1 and if next interval end time is also between it then I can get the length of the itnerval for that and compare it to current smallest interval. 

Is this O(n^2) worst case?

what if one query ends up needing to go through entire intervals array? queries are also unordered.

What if I merge the overlapping itnervals first?

for exmaple:
[[1,3],[2,3]] this is overlapping and i can just keep the smaller itnerval with a greedy approach.

if soprted, I know that I can sagfelty remove 1,3 as its logner and keeping [2,3 ] prevents future overlaps

if I remove overlaps for exmaple I get

[[2,3], [6,6]] <- this doesnt work, I lose the [3, 7] because 6,6 is a smaller itnerval

So i need to keep all the intevals and I need a way that when i go through queries I can index quickly into intervals because it can be out of order. 

Like if i got from querires = 2, 3 I can just ireartively gfo thorugh intervals but then if I get 7, I need to go to end of intevals and then when i get to 1 I need to go back

that doesnt work

Not sure what algo to use here.

Binary search could work. I would need to find the start time that is the right most start that is still < the current query. Maybe sort, and then for each query do bs on
a start times arrays? 

starts = 1, 2, 3, 6 
ends =   3 ,3, 7, 6

queries = 2, 3, 1, 7, 6 ,8

when I get to 2,

I want the range where start <= 2 <= end 

but I want the start to be the greatest start that meets that requirement 
I could use BS but I dont know how I would perserve the actual interval? like maybe return the start and the index? then I could get 2,3?
down to 22 mins gonna try thius approach


'''


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        res = {}
        min_heap = []
        intervals.sort()

        i = 0
        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l, r = intervals[i]
                heapq.heappush(min_heap, (r - l + 1, r))
                i += 1
            
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)
            if min_heap:
                res[q]= min_heap[0][0]
            else:
                res[q] = -1
        
        return [res[q] for q in queries]


























