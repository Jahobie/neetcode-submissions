class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        
        for u, v, c in flights:
            adj[u].append((v,c))

         
        min_cost = [float("inf")] * n #array tracking smallest cost for each node n or float("inf") if it cant reach dst in k stops
        min_cost[src] = 0
        q = deque([(src, 0, 0)]) #starting node, stops, cost

        while q:
            node, stops, cost = q.popleft()
            if stops > k:
                continue
            for nei, price in adj[node]:
                if cost + price < min_cost[nei]:
                    min_cost[nei] = cost + price
                    q.append((nei, stops + 1, cost + price))
                    
        return min_cost[dst] if min_cost[dst] != float("inf") else -1


            


