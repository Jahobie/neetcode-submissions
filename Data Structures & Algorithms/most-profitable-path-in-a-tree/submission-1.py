class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        n = len(amount)
        
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        # Root at 0, build parent and depth
        parent = [-1] * n
        depth  = [0] * n
        order = [0]
        for u in order:
            for v in graph[u]:
                if v != parent[u]:
                    parent[v] = u
                    depth[v] = depth[u] + 1
                    order.append(v)
        
        # Bob's times (walk parent chain from bob to 0)
        bobtime = [n] * n
        u, t = bob, 0
        while u != -1:
            bobtime[u] = t
            t += 1
            u = parent[u]
        
        queue = deque([(0, -1, 0, amount[0])])  # (node, par, time, curr_profit)
        max_profit = float('-inf')

        while queue:
            u, p, t, curr = queue.popleft()
            is_leaf = (u != 0 and len(graph[u]) == 1)
            if is_leaf:
                max_profit = max(max_profit, curr)
            for v in graph[u]:
                if v != p:
                    nt = t + 1
                    gain = amount[v] if nt < bobtime[v] else (amount[v] // 2 if nt == bobtime[v] else 0)
                    queue.append((v, u, nt, curr + gain))

        return max_profit