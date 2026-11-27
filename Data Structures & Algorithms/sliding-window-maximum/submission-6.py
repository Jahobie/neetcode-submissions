'''
[1,2,1,0,4,2,6]

heap = 1, 2, 1 0

while len(heap) > k:
    heap.heappop()

if len(heap) == k:
    res.append(heap[0][0])


'''
import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        heap = []
        res = []

        if k == 1:
            return nums
        
        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))

            while heap and heap[0][1] <= i - k:
                heapq.heappop(heap)

            if heap and i >= k - 1:
                res.append(-heap[0][0])


        return res