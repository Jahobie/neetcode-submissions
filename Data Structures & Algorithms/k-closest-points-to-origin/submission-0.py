class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_distances = []

        for x,y in points:
            distance = -(x*x + y*y)
            heapq.heappush(max_distances, (distance, [x, y]))

            if len(max_distances) > k:
                heapq.heappop(max_distances)
        
        return [distance for point, distance in max_distances]

        




