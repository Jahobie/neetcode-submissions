class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        graph = defaultdict(list)
        email_to_name = {}

        for account in accounts:
            name = account[0]
            first_email = account[1]

            for email in account[1:]:
                graph[first_email].append(email)
                graph[email].append(first_email)
                email_to_name[email] = name
        
        def dfs(email, component, visited):
            visited.add(email)
            component.append(email)
            for neighbor in graph[email]:
                if neighbor not in visited:
                    dfs(neighbor, component, visited)        

                
        visited = set()
        result = []

        for email in graph:
            if email not in visited:
                component = []
                dfs(email, component, visited)
                name = email_to_name[email]
                result.append([name] + sorted(component))

        return result







        