sys.setrecursionlimit(200000)

class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        n = len(amount)
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        bobtimes = {}
        def dfs(node, time, parent):

            if node == 0:
                bobtimes[node] = time
                return True
            
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue

                if dfs(neighbor, time + 1, node):
                    bobtimes[node] = time
                    return True
            return False
            
        dfs(bob, 0, -1)

        q = deque([(0, -1, 0, amount[0])]) # node, parent, time, gain
        max_income = float("-inf")

        while q:
            node, parent, time, gain = q.popleft()
            
            if len(graph[node]) == 1 and node != 0:
                max_income = max(max_income, gain)
                 
            
            for neighbor in graph[node]:
                bobtime = bobtimes[neighbor] if neighbor in bobtimes else float("inf")
                
                if neighbor == parent:
                    continue
                
                if bobtime == time + 1:
                    cost = amount[neighbor] // 2        
                
                elif bobtime < time + 1:
                    cost = 0   
                
                else:
                    cost = amount[neighbor]
                
                q.append((neighbor, node, time + 1, gain + cost))
        
        return max_income


            

            

            
        



class Solution:
    def mostProfitablePath(self, edges: List[List[int]], bob: int, amount: List[int]) -> int:
        n = len(amount)
        graph = defaultdict(list)
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)
        
        bobtimes = {}
        def dfs(node, time, parent):

            if node == 0:
                bobtimes[node] = time
                return True
            
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue

                if dfs(neighbor, time + 1, node):
                    bobtimes[node] = time
                    return True
            return False
            
        dfs(bob, 0, -1)

        q = deque([(0, -1, 0, amount[0])]) # node, parent, time, gain
        max_income = float("-inf")

        while q:
            node, parent, time, gain = q.popleft()
            
            if len(graph[node]) == 1 and node != 0:
                max_income = max(max_income, gain)
                 
            
            for neighbor in graph[node]:
                bobtime = bobtimes[neighbor] if neighbor in bobtimes else float("inf")
                
                if neighbor == parent:
                    continue
                
                if bobtime == time + 1:
                    cost = amount[neighbor] // 2        
                
                elif bobtime < time + 1:
                    cost = 0   
                
                else:
                    cost = amount[neighbor]
                
                q.append((neighbor, node, time + 1, gain + cost))
        
        return max_income


            

            

            
        

