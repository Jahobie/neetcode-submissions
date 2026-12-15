'''
Inital Idea is: 
1. Make an adj list of each src:(dst,cost)
2. Go through adj with BFS
3. Track all paths that go from src -> dst and their cost in a Min heap.
4. If a path has stops > k then pop from the heap
5. if Heap is empty in the end, return -1

THink dijkstras works here but dont remember dijkstras off top of my head.

Need a queue for teh bfs, what should it start with? Should start from src but anything else?
Do I need to store the cost in this queue? 


'''
class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        res = 0
        adj = defaultdict(list)

        for u, v, c in flights:
            adj[u].append((v, c))
        
        q = deque([(src, 0, 0)])

        min_cost = [float("inf")] * n
        min_cost[src] = 0
        while q:
            node, stops, cost = q.popleft()
            
            for nei, price in adj[node]:
                if stops > k:
                    continue
                if cost + price < min_cost[nei] and stops <= k:
                    q.append((nei, stops + 1, cost + price))
                
                if cost + price < min_cost[nei]:
                    min_cost[nei] = cost + price

        return min_cost[dst] if min_cost[dst] != float("inf") else -1


                    
                


