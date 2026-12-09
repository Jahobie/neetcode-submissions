class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        adj = defaultdict(list)

        for employee, boss in enumerate(manager):
            adj[boss].append(employee)


        q = deque([(headID, 0)])
        max_time = 0

        while q:
            employee, time = q.popleft()
            max_time = max(max_time, time)
            
            for boss in adj[employee]:
                if boss == employee:
                    continue
                q.append((boss, time + informTime[employee]))

        return max_time
                
                

            
        
