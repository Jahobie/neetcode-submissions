import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        heap = []
        
        if k == 1:
            return nums
        
        for i, num in enumerate(nums):
            heapq.heappush(heap, (-num, i))

            while heap and heap[0][1] <= i - k:  # while heap  isnt empty and max element in the heap is no longer in the window
                heapq.heappop(heap) # pop from the heap as any element outside window  at top of heap cant contribute to max 
            

            if heap and i - k + 1 >= 0:
                res.append(-heap[0][0])
            
        return res