class Solution:
    from collections import deque, defaultdict

    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        # Build adj list of children for each employee
        children = defaultdict(list)
        for employee, boss in enumerate(manager):
            if boss != -1:
                children[boss].append(employee)
        
        # BFS: (employee, time_when_they_know)
        queue = deque([(headID, 0)])
        max_time = 0
        
        while queue:
            employee, current_time = queue.popleft()
            max_time = max(max_time, current_time)
            
            # Inform all direct reports
            for child in children[employee]:
                queue.append((child, current_time + informTime[employee]))
        
        return max_time